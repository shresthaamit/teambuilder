import random
import math

def create_groups(students):
    students = list(students)
    random.shuffle(students)  # Shuffle to randomize
    n = len(students)

    groups = []

    # Step 1: Calculate minimum number of groups needed (max 5 per group)
    min_groups = math.ceil(n / 5)

    # Step 2: Calculate number of groups that should have 5 members
    groups_of_5 = n - 4 * min_groups  # leftover after giving all groups 4 members
    # groups_of_5 can be 0 up to min_groups
    if groups_of_5 < 0:
        # This happens if n < 4 * min_groups (rare), force all groups to 4
        groups_of_5 = 0

    index = 0
    for i in range(min_groups):
        # Assign group size: first 'groups_of_5' get 5 members, rest get 4
        size = 5 if i < groups_of_5 else 4
        groups.append(students[index:index+size])
        index += size

    return groups
