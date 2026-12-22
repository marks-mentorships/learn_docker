# Exercise: Run one command and leave nothing behind
#
# Print the Python version from the python:3.13.18-slim-bookworm image.
# The container must delete itself when the command ends.
#
# 1. Write one docker run command below. It needs:
#      - the flag that removes the container when it exits
#      - the name dlearn-once
#      - the image python:3.13.18-slim-bookworm
#      - the command:  python --version
# 2. Run this file:  bash run.sh
# 3. Check that it left nothing:  docker ps -a --filter name=dlearn-once
# 4. Press v.
