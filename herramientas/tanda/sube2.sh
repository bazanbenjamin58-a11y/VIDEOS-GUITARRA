# sube un video viejo mejorado: sube2.sh NNb
IFS=$'\t' read -r n id url up < <(grep "^$1	" $SC/up16x.tsv | tail -1)
f=$(ls $SC/va/listos/${1%b}\ *.mp4)
echo "$1 $id $(curl -s -o /dev/null -w '%{http_code}' -X PUT -H 'Content-Type: video/mp4' -H 'If-None-Match: *' --data-binary @"$f" "$up")"
