CREATE VIEW employee_view AS
SELECT employee_id, first_name, last_name FROM employees;

CREATE PROCEDURE update_employee AS
BEGIN
  UPDATE employees SET last_updated = SYSDATE;
EXCEPTION
  WHEN OTHERS THEN
    NULL;
END;