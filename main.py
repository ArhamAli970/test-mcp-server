from fastmcp import FastMCP
#fast api app
import mysql.connector 

mcp = FastMCP(name="expense")

def connect_db():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Arham@123",
        database="expensetracker"
    )
    return conn, conn.cursor()


@mcp.tool()
def add_expense(date, amount, category, subcategory="", note=""):
    """Add expense into database"""
    
    conn, cursor = connect_db()

    cursor.execute(
        "INSERT INTO expenses (date, amount, category, subcategory, note) VALUES (%s,%s,%s,%s,%s)",
        (date, amount, category, subcategory, note)
    )

    conn.commit()
    cursor.close()
    conn.close()

    return f"Expense added: ₹{amount} for {category}"


@mcp.tool()
def list_expense(query):
    """List the expenses according to the query"""
    
    conn, cursor = connect_db()
    cursor.execute("query")
    res = cursor.fetchall()

    cursor.close()
    conn.close()

    return res


if __name__ == "__main__":
    mcp.run()


#add ,list, summarize ,edit ,delete ,credit expense







##integrate server with the claude
#pip installl fastmcp