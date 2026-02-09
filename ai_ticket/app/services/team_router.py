def assign_team(category: str) -> str:
    category = (category or "").lower()

    return {
        "billing": "Billing Team",
        "technical": "Tech Support",
        "account": "Account Team"
    }.get(category, "General Support")
