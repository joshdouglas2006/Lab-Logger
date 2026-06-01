from datetime import datetime
#This is pulling from the datetime library. This could be labled as anything but you always use datetime.now()
now = datetime.now()
#This line is the format for the date and time and put it in this format Year-Month-Day Hour:Minute
current_time = now.strftime("%m-%d-%Y %H:%M")


labname = input("Enter the name of the lab: ")
labsteps = input("What did you do in this lab?: ")
labskills = input("What skills did you learn in this lab?: ")
labproblems = input("Did you encounter any problems during the lab? If so, what were they?, and how did you overcome them?: ")

#adding / allow my to break the line and make it more readable. Since this was a long string I did not want to have to scroll to see it all.
script = "\n\n\n" + current_time + "\n\n" + "What type of lab did you do?: " + labname + "\n\n" + "Lab Steps: " + labsteps + "\n\n" + \
      "Skills Learned: " + labskills + "\n\n" + "Problems Encountered: " + labproblems

print(script)

with open("lablog.txt", "a") as log_file:
    print(log_file.name)
    log_file.write(script + "\n")