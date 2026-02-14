from database.db_manager import DatabaseManager


class LeadModel:

    def __init__(self):
        self.db = DatabaseManager()
        self.conn = self.db.get_connection()

    def add_lead(self, name, phone, course, source):
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO leads (name, phone, course, source)
            VALUES (?, ?, ?, ?)
        """, (name, phone, course, source))
        self.conn.commit()

    def get_all_leads(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM leads ORDER BY created_at DESC")
        return cursor.fetchall()

    def delete_lead(self, lead_id):
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM leads WHERE id=?", (lead_id,))
        self.conn.commit()
