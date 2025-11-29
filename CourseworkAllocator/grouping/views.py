from django.shortcuts import render
from django.http import HttpResponse
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
import io, string

from .logic import create_groups
from .models import GroupSet, Group


def index(request):
    groups = None
    labels = list(string.ascii_uppercase)

    section = ""
    students_raw = ""

    if request.method == "POST":
        section = request.POST.get("section", "").strip()
        students_raw = request.POST.get("students", "")
        action = request.POST.get("action")

        students = [s.strip() for s in students_raw.split("\n") if s.strip()]

        if action == "pdf":
            # Load from session (so no re-shuffle)
            groups = request.session.get("groups")
            section = request.session.get("section")
            return generate_pdf(groups, section)

        if len(students) >= 4:
            groups = create_groups(students)

            # Store in session for PDF consistency
            request.session["groups"] = groups
            request.session["section"] = section

            # Save in DB
            group_set = GroupSet.objects.create(section=section)
            for i, group in enumerate(groups):
                Group.objects.create(
                    group_set=group_set,
                    label=labels[i],
                    members=",".join(group)
                )

    return render(request, "grouping/index.html", {
        "groups": groups,
        "labels": labels,
        "section": section,
        "students_raw": students_raw,
    })


def generate_pdf(groups, section):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)

    styles = getSampleStyleSheet()
    elements = []

    # Title
    title = Paragraph(f"<b>Coursework Group Division – Section {section}</b>", styles['Title'])
    elements.append(title)
    elements.append(Spacer(1, 20))

    labels = list(string.ascii_uppercase)

    for i, group in enumerate(groups):
        header = Paragraph(f"<b>Group {labels[i]} ({len(group)} members)</b>", styles['Heading3'])
        elements.append(header)
        elements.append(Spacer(1, 10))

        data = [[member] for member in group]

        table = Table(data, colWidths=[400])
        table.setStyle(TableStyle([
            ('GRID', (0,0), (-1,-1), 0.7, colors.black),
            ('FONT', (0,0), (-1,-1), 'Helvetica', 11),
            ('BACKGROUND', (0,0), (-1,0), colors.lightgrey),
        ]))

        elements.append(table)
        elements.append(Spacer(1, 20))

    doc.build(elements)
    buffer.seek(0)
    return HttpResponse(buffer, content_type='application/pdf')
