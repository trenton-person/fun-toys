import time
from pypresence import Presence

# dont mind this
client_id = '1528506124620398722'

RPC = Presence(client_id)
RPC.connect()

print("Discord Rich Presence is running! Go check your profile.")


RPC.update(
    state="Now Playing",
    details="Campaign: -1% Complete",
    start=time.time(),  
    large_image="https://i.imgur.com/7XJKNYt.png",
    large_text="Grand Theft Auto VI",
    buttons=[
        {
            "label": "Join Session", 
            "url": "https://dotfic.com/zDyk"  # rock roll idk if this works
        }
    ]
)

# Keeps the script running in the background
try:
    while True:
        time.sleep(15)
except KeyboardInterrupt:
    print("\nShutting down prank...")
    RPC.close()
