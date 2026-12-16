
import pandas as pd
from pandasql import sqldf


df = pd.read_csv(r"D:\IIT_100977_AGENTIC_AI\DAY02\emp_hdr.csv")

print("EMPLOYEE DATA")
print(df)


print("employees salary between 1500 and 2000")

query_a = """
SELECT *
FROM df
WHERE sal BETWEEN 1500 AND 2000
ORDER BY sal DESC
"""

print(sqldf(query_a, locals()))



print("\nemployees sorted by deptno, job and salary")

query_b = """
SELECT *
FROM df
ORDER BY deptno ASC, job ASC, sal DESC
"""

print(sqldf(query_b, locals()))



print("\njobwise employee statistics")

query_c = """
SELECT
    job,
    COUNT(*) AS number_of_employees,
    SUM(sal) AS total_salary,
    AVG(sal) AS average_salary,
    MAX(sal) AS maximum_salary,
    MIN(sal) AS minimum_salary
FROM df
GROUP BY job
"""

print(sqldf(query_c, locals()))
