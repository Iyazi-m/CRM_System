
import sqlite3

def connect_db():
    connection = sqlite3.connect("crm.db")
    return connection

def create_table():
    connection = connect_db()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT,
            company TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def add_customer(name, email, phone, company):
    connection = connect_db()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO customers (name, email, phone, company)
        VALUES (?, ?, ?, ?)
    """, (name, email, phone, company))

    connection.commit()
    connection.close()


def get_customers():
    connection = connect_db()

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM customers")

    customers = cursor.fetchall()

    connection.close()

    return customers


def search_customer(search_term):
    connection = connect_db()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM customers
        WHERE name LIKE ?
        OR email LIKE ?
        OR company LIKE ?
    """, (
        "%" + search_term + "%",
        "%" + search_term + "%",
        "%" + search_term + "%"
    ))

    customers = cursor.fetchall()

    connection.close()

    return customers


def update_customer(customer_id, name, email, phone, company):
    connection = connect_db()

    cursor = connection.cursor()

    cursor.execute("""
        UPDATE customers
        SET name = ?, email = ?, phone = ?, company = ?
        WHERE id = ?
    """, (name, email, phone, company, customer_id))

    connection.commit()
    connection.close()


def delete_customer(customer_id):
    connection = connect_db()

    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM customers
        WHERE id = ?
    """, (customer_id,))

    connection.commit()
    connection.close()


def create_interactions_table():

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS interactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            interaction_type TEXT NOT NULL,
            description TEXT,
            interaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (customer_id) REFERENCES customers(id)
        )
    """)

    connection.commit()
    connection.close()

def add_interaction(customer_id, interaction_type, description):

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO interactions (
            customer_id,
            interaction_type,
            description
        )
        VALUES (?, ?, ?)
    """, (customer_id, interaction_type, description))

    connection.commit()
    connection.close()

def get_interactions(customer_id):

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM interactions
        WHERE customer_id = ?
        ORDER BY interaction_date DESC
    """, (customer_id,))

    interactions = cursor.fetchall()

    connection.close()

    return interactions

def delete_interaction(interaction_id):

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM interactions
        WHERE id = ?
    """, (interaction_id,))

    connection.commit()
    connection.close()

