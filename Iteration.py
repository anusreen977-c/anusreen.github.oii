def recurrence_iteration_solver():
    steps = []

    steps.append("Recurrence Relation:")
    steps.append("T(n) = 3T(n/3) + n\n")

    steps.append("STEP-BY-STEP EXPANSION USING ITERATION METHOD:\n")

    steps.append("Level 0:")
    steps.append("T(n) = 3T(n/3) + n")
    steps.append("Cost at Level 0 = n\n")

    steps.append("Level 1:")
    steps.append("= 3[3T(n/3^2) + (n/3)] + n")
    steps.append("= 3^2 T(n/3^2) + 3(n/3) + n")
    steps.append("= 3^2 T(n/3^2) + n + n")
    steps.append("Cost at Level 1 = n\n")

    steps.append("Level 2:")
    steps.append("= 3^3 T(n/3^3) + n + n + n")
    steps.append("Cost at Level 2 = n\n")

    steps.append("Continuing this pattern...\n")

    steps.append("GENERAL FORM AFTER k LEVELS:")
    steps.append("T(n) = 3^k T(n/3^k) + k * n\n")

    steps.append("STOP CONDITION:")
    steps.append("When n/3^k = 1")
    steps.append("=> n = 3^k")
    steps.append("=> k = log3(n)\n")

    steps.append("Substitute k = log3(n):")
    steps.append("T(n) = 3^log3(n) T(1) + n log3(n)\n")

    steps.append("Since 3^log3(n) = n,")
    steps.append("T(n) = nT(1) + n log3(n)\n")

    steps.append("FINAL ASYMPTOTIC SOLUTION:")
    steps.append("T(n) = Θ(n log n)\n")

    output = "\n".join(steps)
    print(output)

    with open("iteration_results.txt", "w", encoding="utf-8") as f:
        f.write(output)

    print("All steps saved to 'iteration_results.txt'")

recurrence_iteration_solver()