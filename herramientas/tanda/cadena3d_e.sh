export SC=/tmp/claude-0/-home-user/69e3fcde-a3a3-5e4a-93f7-8c2410ca1e7c/scratchpad
esp=$1; shift
[ "$esp" != 0 ] && tail --pid=$esp -f /dev/null
for n in "$@"; do [ -e $SC/f3/parar3d ] && break; bash $SC/ffin.sh $n; done; echo FIN
