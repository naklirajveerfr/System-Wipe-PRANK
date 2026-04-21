import tkinter as tk
import threading
import time
import ctypes
import os
import psutil
from pycaw.pycaw import AudioUtilities, ISimpleAudioVolume
import comtypes
import subprocess
import sys


def install_package(package_name):
    """Installs a Python package using pip."""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package_name])
        print(f"Successfully installed {package_name}.")
    except subprocess.CalledProcessError:
        print(f"Failed to install {package_name}.")

if __name__ == "__main__":
    packages = ["pycaw", "psutil"]
    for package in packages:
        install_package(package)
print("bye bye")
        
def set_system_volume_to_zero():
    """Sets the system volume to 0."""
    sessions = AudioUtilities.GetAllSessions()
    for session in sessions:
        volume = session.SimpleAudioVolume
        if volume:  # Check if the session has volume control
            volume.SetMasterVolume(0.0, None)

def set_system_volume_to_full():
    """Sets the system volume to 100%."""
    sessions = AudioUtilities.GetAllSessions()
    for session in sessions:
        volume = session.SimpleAudioVolume
        if volume:  # Check if the session has volume control
            volume.SetMasterVolume(1.0, None)

def pause_media_players():
    """Attempts to pause all active media player processes."""
    media_players = ["vlc", "spotify", "wmplayer", "itunes", "chrome", "firefox"]

    for proc in psutil.process_iter(['name', 'pid']):
        try:
            process_name = proc.info['name']
            process_pid = proc.info['pid']
            if process_name.lower() in media_players:
                os.system(f"taskkill /PID {process_pid} /T /F")
                print(f"Paused media player: {process_name} (PID: {process_pid})")
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass



def set_system_volume_zero():
    """Set the system volume to zero using the Windows API."""
    try:
        devices = ctypes.windll.winmm.waveOutGetNumDevs()
        for i in range(devices):
            ctypes.windll.winmm.waveOutSetVolume(i, 0)  # Set volume to 0 for each device
    except Exception as e:
        print(f"Error setting volume: {e}")

def update_timer(label):
    """Update the timer every second."""
    remaining_time = 24 * 60 * 60  # 24 hours in seconds
    while remaining_time > 0:
        hours, remainder = divmod(remaining_time, 3600)
        minutes, seconds = divmod(remainder, 60)
        time_str = f"{hours:02}:{minutes:02}:{seconds:02}"
        if label.winfo_exists():  # Check if the label still exists
            label.config(text=f"Time remaining: {time_str}")
        else:
            break  # Exit the loop if the label doesn't exist
        time.sleep(1)
        remaining_time -= 1
    if label.winfo_exists():
        label.config(text="TIME IS UP!")
        pay_button.config(state=tk.NORMAL)

def show_blank_screen():
    """Show a blank screen for 4 seconds."""
    root.configure(bg='black', cursor="none")  # Hide the cursor
    for widget in root.winfo_children():
        widget.destroy()  # Clear any existing widgets

    label = tk.Label(root, text="", bg='black')
    label.pack(fill=tk.BOTH, expand=True)

    # Transition to the hacked menu after 4 seconds
    root.after(10000, show_hacked_menu)

def show_hacked_menu():
    """Show the 'You have been hacked' menu."""
    root.configure(bg='black', cursor="none")  # Continue to hide the cursor
    for widget in root.winfo_children():
        widget.destroy()  # Clear any existing widgets

    # Create a frame for the menu
    frame = tk.Frame(root, bg='black')
    frame.pack(fill=tk.BOTH, expand=True)

    # Pixelated text
    title_label = tk.Label(frame, text="!!! YOU HAVE BEEN HACKED !!!",
                           fg='white', bg='black', font=("Courier", 16, "bold"), justify='left', anchor='nw')
    title_label.pack(anchor='nw')

    info_label = tk.Label(frame, text="Your personal files are encrypted.\nPay $10,000 or Bitcoin to recover your data.",
                          fg='white', bg='black', font=("Courier", 14), justify='left', anchor='nw')
    info_label.pack(anchor='nw')

    timer_label = tk.Label(frame, text="", fg='white', bg='black', font=("Courier", 14))
    timer_label.pack(anchor='nw')

    instructions_label = tk.Label(frame, text="Press P to get Google Pay QR\nPress O to see how to get Bitcoin\nPress N to get help",
                                  fg='white', bg='black', font=("Courier", 12), justify='left', anchor='nw')
    instructions_label.pack(anchor='nw')

    # Start the timer thread
    timer_thread = threading.Thread(target=update_timer, args=(timer_label,))
    timer_thread.daemon = True
    timer_thread.start()

    # Bind keys to show prank message
    root.bind("<KeyPress-p>", show_prank_message)
    root.bind("<KeyPress-o>", show_prank_message)
    root.bind("<KeyPress-n>", show_prank_message)

def show_prank_message(event=None):
    """Show the prank message and close the application."""
    for widget in root.winfo_children():
        widget.destroy()  # Clear any existing widgets
    
    # Show prank message
    prank_label = tk.Label(root, text="Just kidding! This is a prank. Don't worry.",
                          fg='white', bg='black', font=("Courier", 16, "bold"), justify='left', anchor='nw')
    prank_label.pack(anchor='nw')
    root.update()
    
    # Close the application after 2 seconds
    set_system_volume_to_full()
    root.after(2000, root.destroy)

def shutdown(event=None):
    """Close the application without showing any message."""
    set_system_volume_to_full()
    root.destroy()

def start():
    """Start the sequence by showing the black screen and then the error message."""
    root.after(5000, show_no_bootable_device_message)  # Show the message after 5 seconds

def show_no_bootable_device_message():
    """Show the 'No bootable device found' message."""
    root.configure(bg='black', cursor="none")  # Hide the cursor
    for widget in root.winfo_children():
        widget.destroy()  # Clear any existing widgets

    # Create a frame for the message
    frame = tk.Frame(root, bg='black')
    frame.pack(fill=tk.BOTH, expand=True)

    # Pixelated text
    label = tk.Label(frame, text="No bootable device found\n\nPress F1 key to retry boot\nPress F2 to shutdown",
                     fg='white', bg='black', font=("Courier", 16, "bold"), justify='left', anchor='nw')
    label.pack(anchor='nw')

    root.update()

    # Bind F1 and F2 keys
    root.bind("<F1>", lambda event: show_blank_screen())
    root.bind("<F2>", shutdown)

# Main application
root = tk.Tk()
root.attributes('-fullscreen', True)  # Make the window fullscreen
root.configure(bg='black', cursor="none")  # Set initial background color to black and hide the cursor

set_system_volume_to_zero()  # Set the system volume to zero
pause_media_players()
root.after(0, start)  # Start by showing the black screen immediately
root.mainloop()
