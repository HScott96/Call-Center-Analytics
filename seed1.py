from faker import Faker
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Customer
import random

fake = Faker()



def customer_information(session: Session):

    for _ in range(1000):

        fake_datetime = fake.date_time_this_year()
        day_of_week = fake_datetime.strftime("%A")

        if day_of_week in ["Monday", "Friday"]:
            wait = random.randint(5, 16)
        else:
            wait = random.randint(2, 45)
        customer_data = {
            "customer_name": fake.name(),
            "wait_time": wait,
            "day_of_week": day_of_week,
            "time_stamp": fake_datetime,
            "issue_category": random.choice([
                "Billing",
                "Technical",
                "Service",
                "Account",
            ]),
            "hour_of_day": fake_datetime.strftime("%H:%M"),
            "resolution_status": random.choice([True, False])
        }

        customer = Customer(**customer_data)

        session.add(customer)

    session.commit()

    print("1000 fake customers added successfully!")


def main():

    session: Session = SessionLocal()

    try:
        # delete old rows
        session.query(Customer).delete()

        # add new fake rows
        customer_information(session)

    finally:
        session.close()

if __name__ == "__main__":
    main()