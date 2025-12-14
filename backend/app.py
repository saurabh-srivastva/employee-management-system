from flask import Flask, jsonify, request
from flask_cors import CORS
from database import get_db_connection

app = Flask(__name__)
CORS(app)

# ------------------ HEALTH CHECK ------------------
@app.route("/api/health")
def health_check():
    return jsonify({
        "status": "Backend running",
        "message": "Employee Management System API"
    })


# ------------------ ADD EMPLOYEE ------------------
@app.route("/api/employees", methods=["POST"])
def add_employee():
    data = request.get_json()

    name = data.get("name")
    role = data.get("role")

    if not name or not role:
        return jsonify({"error": "Name and role required"}), 400

    conn = get_db_connection()

    # Generate next employee ID (ABC001 format)
    last = conn.execute(
        "SELECT employee_id FROM employees ORDER BY id DESC LIMIT 1"
    ).fetchone()

    if last:
        last_num = int(last["employee_id"].replace("ABC", ""))
        new_employee_id = f"ABC{last_num + 1:03d}"
    else:
        new_employee_id = "ABC001"

    conn.execute(
        "INSERT INTO employees (employee_id, name, role) VALUES (?, ?, ?)",
        (new_employee_id, name, role)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Employee added",
        "employeeId": new_employee_id
    }), 201


# ------------------ GET EMPLOYEES ------------------
@app.route("/api/employees", methods=["GET"])
def get_employees():
    conn = get_db_connection()
    rows = conn.execute("SELECT * FROM employees").fetchall()
    conn.close()

    employees = []
    for row in rows:
        employees.append({
            "id": row["id"],
            "employeeId": row["employee_id"],
            "name": row["name"],
            "role": row["role"]
        })

    return jsonify(employees)


# ------------------ ADD ATTENDANCE ------------------
@app.route("/api/attendance", methods=["POST"])
def add_attendance():
    data = request.get_json()

    name = data.get("name")
    date = data.get("date")
    present = data.get("present")

    if not name or not date:
        return jsonify({"error": "Name and date required"}), 400

    conn = get_db_connection()
    conn.execute(
        "INSERT INTO attendance (employee_name, date, present) VALUES (?, ?, ?)",
        (name, date, int(present))
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "Attendance added"}), 201


# ------------------ GET ATTENDANCE ------------------
@app.route("/api/attendance", methods=["GET"])
def get_attendance():
    conn = get_db_connection()
    rows = conn.execute("SELECT * FROM attendance").fetchall()
    conn.close()

    records = []
    for row in rows:
        records.append({
            "id": row["id"],
            "name": row["employee_name"],
            "date": row["date"],
            "present": bool(row["present"])
        })

    return jsonify(records)


# ------------------ ADD SALARY ------------------
@app.route("/api/salary", methods=["POST"])
def add_salary():
    data = request.get_json()

    name = data.get("name")
    basic = data.get("basic")
    working_days = data.get("workingDays")
    present_days = data.get("presentDays")

    if not name or not basic or not working_days or not present_days:
        return jsonify({"error": "All fields required"}), 400

    final_salary = (float(basic) / int(working_days)) * int(present_days)

    conn = get_db_connection()
    conn.execute(
        """
        INSERT INTO salary
        (employee_name, basic, working_days, present_days, final_salary)
        VALUES (?, ?, ?, ?, ?)
        """,
        (name, basic, working_days, present_days, final_salary)
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "Salary record added"}), 201


# ------------------ GET SALARY ------------------
@app.route("/api/salary", methods=["GET"])
def get_salary():
    conn = get_db_connection()
    rows = conn.execute("SELECT * FROM salary").fetchall()
    conn.close()

    records = []
    for row in rows:
        records.append({
            "id": row["id"],
            "name": row["employee_name"],
            "finalSalary": round(row["final_salary"], 2)
        })

    return jsonify(records)


if __name__ == "__main__":
    app.run(debug=True)
