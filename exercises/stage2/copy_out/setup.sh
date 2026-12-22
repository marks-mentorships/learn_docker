# Runs the report container, which stops when it is done. Given: do not edit.
docker rm -f dlearn-report >/dev/null 2>&1
docker run --name dlearn-report alpine:3.25.1 sh -c \
  'mkdir /out && printf "city,bookings\nHanoi,44\nDa Nang,43\nHoi An,51\nDa Lat,58\n" > /out/summary.csv'
echo "dlearn-report has finished."
