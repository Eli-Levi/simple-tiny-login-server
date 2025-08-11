from flask import Flask
import json
import os
import logging
import printColors as colors

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | %(name)s | %(levelname)s | %(message)s',
    handlers=[
        logging.FileHandler("app.log"),  # Log to a file
        logging.StreamHandler()          # Also log to the console
    ]
)

app = Flask(__name__)

@app.route("/")
def welcome():
    logging.info("the user has accessed the path /")
    return colors.printBlack("Welcome to my system. Please log in.")


@app.route("/login/<name>")
def authenticate(name):
        allowed_name_list, allowed_names = getAccessList()
        logging.info("The user has accessed the login with the name " + name)
        if name in allowed_names:
            logging.info("Name " + name + " exists in access list. Access granted")
            response = colors.printGreen("Access Granted")
        else:
            logging.warning("Name " + name + " doesn't exist in access list. Access denied")
            response = colors.printRed("Access Denied")
        return response

@app.route("/addName/<name>")
def addNameToAccessList(name):
    logging.warning("The user has accessed addName with the name " + name)
    with open("./config.json", 'r') as config:
        allowed_name_list = json.load(config)
        allowed_name_list.append(name)
        logging.info("The allowed name list is: " + str(allowed_name_list))
        
    with open("./config.json", 'w') as config:
        json.dump(allowed_name_list, config, indent=4)    
    logging.warning("The name " + name + " was added to access list")
    return colors.printGreen("Name " + name + " was added sucessfully")

def getAccessList():
    with open("./config.json", 'r') as config:
        allowed_name_list = json.load(config)
        allowed_names = set(allowed_name_list)
    return (allowed_name_list, allowed_names)
     
try:
    allowed_name_list, allowed_names = getAccessList()
    logging.info("The allowed name list is: " + str(allowed_name_list))
except FileNotFoundError:
    logging.critical("Error: Config file missing")

if __name__ == "__main__":
    # You must start the server up if this is the file that's being run instead of imported.
    app.run(host= os.environ.get("HOST_IP"), port=80) #Look at part 1 & 2 for explanation - has to do with dynamic addresss. to make it accessable from within the docker container