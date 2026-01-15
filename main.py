#!/usr/bin/env python3

import os
import getpass
import platform
from datetime import datetime

print ("=" * 30)
print ("Hello System")
print ("=" * 30)

print("User:  ", getpass.getuser())
print("Os: ", platform.system())
print("Machine: ",platform.machine())
print("Python: ", platform.python_version())
print("Time: ", datetime.now().strftime("%Y-%-m%-d %H:%M:%S"))
print("Folder: ", os.getcwd())