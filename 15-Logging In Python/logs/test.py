from logger import logging

def add(a,b):
    logging.debug("The addition operation is going on..")
    return a+b

logging.debug("The addition function is called.......")

add(10,15)