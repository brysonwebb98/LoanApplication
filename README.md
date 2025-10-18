# Loan Application Project

## Program Overview

The goal of this project is to strengthen my skills as a software engineer by building a real-world data analysis example.

The software I developed is a **loan application system**, inspired by my experience working for a credit union. The program allows users to apply for loans, and it provides underwriters with tools to review and manage applications.

Underwriters can view loan applications by status:

- Approved
- Pending
- Denied
- All
- Filtered (First Name, Last Name, Email)

After an applicant submits their loan, their information is stored in a cloud database.

[Software Demo Video](https://youtu.be/NVjD_SG1mgY)

# Cloud Database

The cloud database I chose to use is MongoDB. The structure of the database consists of a list of dictionaries, where each dictionary represents a document. When pulling data from the database, it behaves similarly to working with data from a JSON file.

# Development Environment

**Programming Language**
- Python 3

**Libraries Used**
- Datetime 
- Pymongo

**Database**
- MongoDB (Cloud)

# Useful Websites

* [Stack Overflow](https://stackoverflow.com/)
* [Mongo DB](https://www.mongodb.com/resources/basics/databases/cloud-databases)
* [Database Options](https://www.oreilly.com/library/view/an-introduction-to/9781492044857/ch01.html)


# Future Work

- Due to the scope of time, I would like to further develop the loan application process to make it more complete and realistic.
- I plan to add an automated decision feature that approves or denies applications instantly based on financial ratios.
- I would also like to restructure the database by organizing it into multiple related classes.