IFS=$'\t' read -r n id url up < <(grep "^$1	" $SC/up16x.tsv)
f=$(ls /home/user/videos-guitarra/listos/$1\ *.mp4)
echo "$1 $id $(curl -s -o /dev/null -w '%{http_code}' -X PUT -H 'Content-Type: video/mp4' -H 'If-None-Match: *' --data-binary @"$f" "$up")"
