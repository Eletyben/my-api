"""
blocklist.py
This is the file that contain the blocklist ot the JWT tokens.It will be imported
by app and the logout resourced so that tokens can be added to the blocklist when
the use logs out.

"""

BLOCKLIST = set()