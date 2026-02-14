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

    def get_all_leads(self, search=""):
        cursor = self.conn.cursor()

        if search:
            cursor.execute("""
                SELECT * FROM leads
                WHERE name LIKE ? OR phone LIKE ?
                ORDER BY created_at DESC
            """, (f"%{search}%", f"%{search}%"))
        else:
            cursor.execute("SELECT * FROM leads ORDER BY created_at DESC")

        return cursor.fetchall()

    def update_lead(self, lead_id, status=None, priority=None):
        cursor = self.conn.cursor()

        if status:
            cursor.execute("UPDATE leads SET status=? WHERE id=?", (status, lead_id))

        if priority:
            cursor.execute("UPDATE leads SET priority=? WHERE id=?", (priority, lead_id))

        self.conn.commit()

    def delete_lead(self, lead_id):
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM leads WHERE id=?", (lead_id,))
        self.conn.commit()
