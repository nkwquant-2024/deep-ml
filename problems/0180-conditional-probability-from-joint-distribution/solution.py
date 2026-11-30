def conditional_probability(joint_distribution: dict) -> float:
    p_ab = joint_distribution[('A', 'B')]
    p_b = p_ab + joint_distribution[('`A', 'B')]

    return round(p_ab / p_b, 4)