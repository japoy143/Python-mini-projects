from datetime import date, timedelta
from database import (
    list_renewals,
    init_db,
    add_renewal,
    get_renewal,
    renew_item,
    cancel,
    delete_item,
)


def check_radar():
    today = date.today()
    rows = list_renewals()
    urgent = []

    for row in rows:
        id, name, category, purchase_date, expiry_date, reminder_days, status, notes = (
            row
        )

        if status != "active":
            continue

        if reminder_days is None:
            continue  # or reminder_days = 7

        converted_expiry_date = date.fromisoformat(expiry_date)

        days_left = (converted_expiry_date - today).days

        if days_left < 0:
            urgent.append(row)
        elif days_left <= reminder_days:
            urgent.append(row)
        else:
            continue

    return urgent


def main():
    init_db()

    while True:
        print("\n1) Add  2) List  3) Radar  4) Renew  5) Cancel  6) Delete  0) Quit")
        try:
            choice = input("> ").strip()

            match choice:
                case "0":
                    print("Quitting...")
                    break
                case "1":
                    try:
                        name = input("name: ")
                        category = input("category: ")
                        purchase_date = input("purchase_date: ")
                        expiry_date = input("expiry_date: ")
                        reminder_days = int(input("reminder_days: "))
                        notes = input("notes: ")
                        add_renewal(
                            name,
                            category,
                            purchase_date,
                            expiry_date,
                            reminder_days,
                            notes,
                        )

                    except Exception as error:
                        print(f"Error: ${error}")
                    finally:
                        print("Select New Transaction")

                case "2":
                    renewals = list_renewals()
                    print(renewals)

                case "3":
                    urgent = check_radar()
                    print(urgent)

                case "4":
                    try:
                        renewal_id = int(input("renewal id: "))
                        renewal = get_renewal(renewal_id)

                        expiry_date = date.fromisoformat(renewal[4])
                        new_expiry_date = expiry_date + timedelta(days=30)
                        print(new_expiry_date)
                        renew_item(renewal_id, str(new_expiry_date))
                        print("Successfully Renewed")
                    except Exception as error:
                        print(f"Error: {error}")
                        print("Failed Renewing")
                    finally:
                        print("Select New Transaction")

                case "5":
                    try:
                        renewal_id = int(input("renewal id: "))

                        cancel(renewal_id)
                        print("Successfully Canceled")
                    except Exception as error:
                        print(f"Error: {error}")
                        print("Failed Cancellation")
                    finally:
                        print("Select New Transaction")

                case "6":
                    try:
                        renewal_id = int(input("renewal id: "))

                        delete_item(renewal_id)
                        print("Successfully deleted")
                    except Exception as error:
                        print(f"Error: {error}")
                        print("Failed deletion")
                    finally:
                        print("Select New Transaction")

                case _:
                    print("Invalid Selection")
        except Exception as error:
            print(f"Error: {error}")

        finally:
            print("Please input valid selection")


if __name__ == "__main__":
    main()
