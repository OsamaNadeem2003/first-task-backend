Introduction:
Hello,
This is my project.
It is a simple Python CLI application for managing products using CRUD operations.
//////////////////////////////////////////////////////////////////////////////////////////////////
Project Structure:
I divided the project into simple files:
db file for database connection,
product file for the products table,
work file for CRUD operations,
cli file for commands using click,
and main.py to run the project.
//////////////////////////////////////////////////////////////////////////////////////////////////
Database:

I created a PostgreSQL database called products_db,
and inside it there is a table called products.

//////////////////////////////////////////////////////////////////////////////////////////////////

Environment File (.env):

In this file, I added DATABASE_URL to connect to the database.


//////////////////////////////////////////////////////////////////////////////////////////////////
Running Commands:  python main.py list
Add Product :      python main.py add "product name " price is a number                             //  python main.py add "Phone" 10
Get Product by ID: python main.py get id (Note: The id is a number and it increases automatically) // python main.py get 1 
Update Product:    python main.py update id "Newname" newprice                                    //python main.py update 1 "NewPhone" 20
Delete Product:    python main.py delete id                                                      // python main.py delete 1
//////////////////////////////////////////////////////////////////////////////////////////////////
Conclusion:
This project performs CRUD operations using a CLI.
BY: OSAMA NADEEM DRAIDI 
Thank you.