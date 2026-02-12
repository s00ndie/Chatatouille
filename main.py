from project_manager import ProjectManager
from task_manager import TaskManager
from utils import print_projects, print_tasks, print_projects_summary, ask, ask_status
from models import TaskStatus


def main():
    pm = ProjectManager()
    tm = TaskManager(pm)

    while True:
        print("\n=== Project & Taak Beheer ===")
        print("1. Nieuw project aanmaken")
        print("2. Taak toevoegen aan project")
        print("3. Projecten tonen")
        print("4. Taken in project tonen")
        print("5. Status taak wijzigen")
        print("6. Taak verwijderen")
        print("7. Project sluiten")
        print("8. Overzicht alle projecten")
        print("9. Project verwijderen")
        print("10. Afsluiten")

        keuze = ask("Kies optie (1-10): ")

        try:
            if keuze == "1":
                naam = ask("Projectnaam: ")
                if not naam:
                    print("Naam mag niet leeg zijn.")
                    continue
                oms = ask("Omschrijving (optioneel): ")
                pm.create_project(naam, oms)
                print(f"Project '{naam}' succesvol aangemaakt.")

            elif keuze == "2":
                proj = ask("Projectnaam: ")
                titel = ask("Titel taak: ")
                if not titel:
                    print("Titel mag niet leeg zijn.")
                    continue
                oms = ask("Omschrijving (optioneel): ")
                tm.add_task(proj, titel, oms)
                print("Taak toegevoegd.")

            elif keuze == "3":
                print_projects(pm.list_projects())

            elif keuze == "4":
                proj = ask("Projectnaam: ")
                p = pm.get_project(proj)
                if p:
                    print(f"\nProject: {p.name} ({'Gesloten' if p.is_closed else 'Actief'})")
                    print_tasks(p.tasks)
                else:
                    print("Project niet gevonden.")

            elif keuze == "5":
                proj = ask("Projectnaam: ")
                titel = ask("Titel taak: ")
                nieuw_status = ask_status()
                tm.update_task_status(proj, titel, nieuw_status)
                print("Status bijgewerkt.")

            elif keuze == "6":
                proj = ask("Projectnaam: ")
                titel = ask("Titel taak: ")
                tm.delete_task(proj, titel)
                print("Taak verwijderd.")

            elif keuze == "7":
                proj = ask("Projectnaam: ")
                pm.close_project(proj)
                print("Project succesvol gesloten.")

            elif keuze == "8":
                samenv = pm.get_projects_summary()
                print_projects_summary(samenv)

            elif keuze == "9":
                proj = ask("Projectnaam: ")
                pm.delete_project(proj)
                print("Project verwijderd.")

            elif keuze == "10":
                print("Tot ziens!")
                break

            else:
                print("Ongeldige keuze, probeer opnieuw.")

        except ValueError as e:
            print(f"Fout: {e}")
        except Exception as e:
            print(f"Onverwachte fout: {e}")


if __name__ == "__main__":
    main()