
import tkinter as tk
from tkinter import messagebox
import os
import paho.mqtt.client as paho
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# MQTT Configuration from environment or defaults
MQTT_BROKER = os.getenv('MQTT_BROKER', 'broker.hivemq.com')
MQTT_TOPIC = os.getenv('MQTT_TOPIC', 'ESEiot/1819sep')

#################
def function1():
    messagebox.showinfo("Info", "Roomba - Function 1")
    client.publish(MQTT_TOPIC, "function1")

def function2():
    messagebox.showinfo("Info", "Roomba - Function 2")
    client.publish(MQTT_TOPIC, "function2")

def function3():
    messagebox.showinfo("Info", "Roomba - Function 3")
    client.publish(MQTT_TOPIC, "function3")

def function4():
    messagebox.showinfo("Info", "Roomba - Function 4")
    client.publish(MQTT_TOPIC, "function4")


# MQTT Client setup
client = paho.Client()
client.connect(MQTT_BROKER)

# GUI Setup
root = tk.Tk()
topframe = tk.Frame(root)
topframe.pack()
bottomframe = tk.Frame(root)
bottomframe.pack()
lastframe = tk.Frame(root)
lastframe.pack()
root.title('Roomba Control')

# Buttons
button1 = tk.Button(topframe, text="Button1", command=function1)
button2 = tk.Button(topframe, text="Button2", command=function2)
button3 = tk.Button(topframe, text="Button3", command=function3)
button4 = tk.Button(topframe, text="Button4", command=function4)

button5 = tk.Button(lastframe, text="Confirm", command=function4)
button6 = tk.Button(lastframe, text="Confirm", command=function4)

# Entry fields
tk.Label(bottomframe, text='Data1').grid(row=0)
tk.Label(bottomframe, text='Data2').grid(row=1)
e1 = tk.Entry(bottomframe)
e2 = tk.Entry(bottomframe)
e1.grid(row=0, column=1)
e2.grid(row=1, column=1) 

button1.pack()
button2.pack()
button3.pack()
button4.pack()
button5.pack()
button6.pack()

#user_input = strvar.get()


root.mainloop()
