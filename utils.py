from models import Project, Task, TaskStatus


def print_projects(projects: list[Project]):
    if not projects:
        print("\nEr zijn nog geen projecten.")
        return
    print("\nLijst van projecten:")
    print("-" * 60)
    for p in projects:
        print(f"• {p.name}")
        print(f"  Beschrijving: {p.description or 'geen'}")
        print(f"  Status: {'Gesloten' if p.is_closed else 'Actief'}")
        print(f"  Aantal taken: {len(p.tasks)}")
        print(f"  Gemaakt op: {p.created_at.strftime('%Y-%m-%d %H:%M')}")
        print("-" * 60)


def print_tasks(tasks: list[Task]):
    if not tasks:
        print("Geen taken in dit project.")
        return
    print("\nTaken:")
    print("-" * 70)
    for t in tasks:
        print(f"• {t.title}")
        print(f"  Beschrijving: {t.description or 'geen'}")
        print(f"  Status: {t.status.value}")
        print(f"  Gemaakt: {t.created_at.strftime('%Y-%m-%d %H:%M')}")
        print(f"  Laatst bijgewerkt: {t.updated_at.strftime('%Y-%m-%d %H:%M')}")
        print("-" * 70)


def print_projects_summary(summary):
    if not summary:
        print("\nGeen projecten om weer te geven.")
        return

    print("\n=== Overzicht alle projecten ===")
    print("-" * 90)
    print(f"{'Naam':<20} {'Taken':<6} {'Nieuw':<6} {'Bezig':<6} {'Klaar':<6} {'Voortgang':<10} {'Status':<10} {'Gemaakt op':<16}")
    print("-" * 90)

    for item in sorted(summary, key=lambda x: x["name"]):
        prog = f"{item['progress']}%"
        if item["progress"] == 100:
            prog += " ✓"
        print(f"{item['name']:<20} {item['total_tasks']:<6} {item['nieuw']:<6} {item['in_behandeling']:<6} {item['voltooid']:<6} {prog:<10} {item['status']:<10} {item['created']:<16}")
    print("-" * 90)


def ask(prompt: str) -> str:
    return input(prompt).strip()


def ask_status() -> TaskStatus:
    while True:
        s = ask("Nieuwe status (Nieuw, In behandeling, Voltooid): ").strip()
        try:
            return TaskStatus(s)
        except ValueError:
            print("Ongeldige status. Probeer opnieuw.")