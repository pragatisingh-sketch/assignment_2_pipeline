import sqlite3

DB_NAME = "users.db"

def run_insights():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    print("\n📊 BUSINESS INSIGHTS\n")

    # 1. Total users
    cursor.execute("SELECT COUNT(*) FROM users")
    total_users = cursor.fetchone()[0]
    print(f"👤 Total Users: {total_users}")

    # 2. Users per city
    print("\n🏙 Users per City:")
    cursor.execute("""
        SELECT city, COUNT(*) 
        FROM users 
        GROUP BY city
        ORDER BY COUNT(*) DESC
    """)
    for city, count in cursor.fetchall():
        print(f"  {city}: {count}")

    # 3. Users with company names
    cursor.execute("""
        SELECT COUNT(*) 
        FROM users 
        WHERE company IS NOT NULL AND company != ''
    """)
    company_users = cursor.fetchone()[0]
    print(f"\n🏢 Users associated with a company: {company_users}")

    # 4. Email domains distribution
    print("\n📧 Email Domains:")
    cursor.execute("""
        SELECT 
            SUBSTR(email, INSTR(email, '@') + 1) AS domain,
            COUNT(*)
        FROM users
        GROUP BY domain
        ORDER BY COUNT(*) DESC
    """)
    for domain, count in cursor.fetchall():
        print(f"  {domain}: {count}")

    conn.close()


if __name__ == "__main__":
    run_insights()
