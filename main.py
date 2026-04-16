from database import create_table,add_application,view_applications,delete_application,update_status,search_jobs,sort_jobs,filter_by_status

create_table()

while True:
    print("\n==== JOB TRACKER ====")
    print("1. Add Job")
    print("2. view Jobs")
    print("3. Exit")
    print("4.Delete Job")
    print("5.Update Status")
    print("6.Search Job")
    print("7.Sort Jobs")
    print("8.Filter by Status")

    choice=input("Enter your choice:")

    if choice=="1":
        company=input("Enter company name:")
        role=input("Enter role:")
        status=input("Enter status:")
        date=input("Enter applied date (YYYY-MM-DD):")
        email=input("Enter HR email:")

        add_application(company,role,status,date,email)
        print("Job added Successfully!")

    elif choice=="2":
        jobs=view_applications()
        print("\n📋Job Applications")

        print(f"\n{'ID':3} | {'Company':<10} | {'Role':<20} | {'Status':<10} | {'Date':<12} | Email")
        print("-" * 80)

        for job in jobs:
            print(f"{job[0]:<3} | {job[1]:<10} | {job[2]:<20} | {job[3]:<10} | {job[4]:<12} | {job[5]}")
    elif choice=="4":
        job_id=input("Enter Job ID to delete:")
        delete_application(job_id)
        print("🗑️Job deleted successfully!")
    elif choice=="5":
        job_id=input("Enter Job ID:")
        new_status=input("Enter new status(Applied/Interview/Selected/Rejected):")
        update_status(job_id,new_status)
        print("Status updated sucessfully!")
    elif choice=="6":
        keyword=input("Enter company or status to search:")
        results=search_jobs(keyword)
        print("\n🔍 Search Results:")
        print(f"{'ID':<3} |  {'Company':<15} | {'Role':<25} | {'Status':<12} | {'Date':<12} | Email")
        print("-" * 90)

        for job in results:
            print(f"{job[0]:<3} | {job[1]:<15} | {job[2]:<25} | {job[3]:<12} | {job[4]:<12} | {job[5]}")
    elif choice=="7":
        jobs=sort_jobs()
        print("\n📊 Sorted Jobs (Latest First):")
        print(f"{'ID':<3} | {'Company':<15} | {'Role':<25} | {'Status':<12} | {'Date':<12} | Email")
        print("-" * 90)

        for job in jobs:
            print(f"{job[0]:<3} | {job[1]:<15} | {job[2]:<25} | {job[3]:<12} | {job[4]:<12} | {job[5]}")
    elif choice=="8":
        status=input("Enter status(Applied/Rejected/etc):")
        jobs=filter_by_status(status)
        print("\n📌 Filtered Results:")
        print(f"{'ID':<3} | {'Company':<15} | {'Role':<25} | {'Status':<12} | {'Date':<12} | Email")
        print("-" * 90)

        for job in jobs:
            print(f"{job[0]:<3} | {job[1]:<15} | {job[2]:<25} | {job[3]:<12} | {job[4]:<12} | {job[5]}")
    elif choice=="3":
        print("Exiting")
        break
    else:
        print("Invalid choice")


