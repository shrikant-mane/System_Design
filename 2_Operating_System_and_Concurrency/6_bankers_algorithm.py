
# Available resources
available = [3, 3, 4]

# Maximum resources each process may require
maximum = [
    [7, 5, 3],  # P0
    [3, 2, 2],  # P1
    [9, 0, 2],  # P2
    [2, 2, 2],  # P3
    [4, 3, 3]   # P4
]

# Currently allocated resources
allocation = [
    [0, 1, 0],  # P0
    [2, 0, 0],  # P1
    [3, 0, 2],  # P2
    [2, 1, 1],  # P3
    [0, 0, 2]   # P4
]


def bankers_safety_check(available, maximum, allocation):

    process_count = len(allocation)
    resource_count = len(available)

    need = []

    for i in range(process_count):
        process_need = []

        for j in range(resource_count):
            process_need.append(
                maximum[i][j] - allocation[i][j]
            )

        need.append(process_need)

    # Work represents currently available resources
    work = available.copy()

    # Track completed processes
    finish = [False] * process_count

    safe_sequence = []

    while len(safe_sequence) < process_count:

        found = False

        for i in range(process_count):

            if finish[i]:
                continue

            # Check if this process can finish
            can_finish = all(
                need[i][j] <= work[j]
                for j in range(resource_count)
            )

            if can_finish:

                # Process finishes and releases its resources
                for j in range(resource_count):
                    work[j] += allocation[i][j]

                finish[i] = True
                safe_sequence.append(f"P{i}")
                found = True

        if not found:
            print("System is in an unsafe state")
            return False

    print("System is in a safe state")
    print("Safe sequence:", " -> ".join(safe_sequence))

    return True


bankers_safety_check(available, maximum, allocation)
