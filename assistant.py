from flask import redirect, render_template, session
import sqlite3
from functools import wraps
# from cs50


def login_required(f):
    """
    Decorate routes to require login.

    https://flask.palletsprojects.com/en/latest/patterns/viewdecorators/
    """

    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get("user_id") is None:
            return redirect("/login")
        return f(*args, **kwargs)

    return decorated_function


def apology(message, code=400):
    """Render message as an apology to user."""

    def escape(s):
        """
        Escape special characters.

        https://github.com/jacebrowning/memegen#special-characters
        """
        for old, new in [
            ("-", "--"),
            (" ", "-"),
            ("_", "__"),
            ("?", "~q"),
            ("%", "~p"),
            ("#", "~h"),
            ("/", "~s"),
            ('"', "''"),
        ]:
            s = s.replace(old, new)
        return s

    return render_template("apology.html", top=code, bottom=escape(message)), code

# ended up not using this function because I needed a more complex class to use sql
# creating an sql function to use. cs50 guided me on essential features necessary 
# this query only takes one argument: def sql(query)
# def sql(query, *args, **query_type): 
   # before did not use with and used db=sqlite3.connect("estimate.db") abnd also had db.close at the end but apparently with
   # gets rid of that need. Apparently the connection must be closed before returning the data. Use of google
   # with sqlite3.connect("estimate.db") as db:
    # cursor = db.cursor()
    # cursor.execute(query, args)
    # db.commit()
    # result = cursor.fetchall()
    # checking if result is empty since fetchall works ffor existing data
    # if query_type=="SELECT": 
    #    result = cursor.fetchall()
    #    return result
    #  elif not result and query_type=="INSERT":
    #     for_insert= cursor.lastrowid
    #     return for_insert
    #  else:
    #    return []
    
     