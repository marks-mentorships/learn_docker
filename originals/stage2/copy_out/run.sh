# Exercise: Rescue a file from a stopped container
#
# A container wrote a report, then stopped. The file is still inside it.
#
# 1. Run:  bash setup.sh
# 2. The container is dlearn-report. The file is /out/summary.csv
# 3. Write one command below that copies it to this folder as summary.csv
#    (docker exec does not work here: the container is not running)
# 4. Run this file:  bash run.sh
# 5. Read it:  cat summary.csv      Then press v.
