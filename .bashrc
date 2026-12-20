. .bash_aliases
#export pyVerLen=${#VIRTUAL_ENV_PROMPT}
#sudo swapon
PS1='[\u@\h \W]\$ '
ipUtil=`which ip`
IP=`${ipUtil} addr show dev eth0`
IP=`echo $IP|awk '{match($0,/[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+/); ip = substr($0,RSTART,RLENGTH); print ip}'`
#if [ -z $IP ]; then
#  IP=10.121.12.128
#  sudo ip link set eno1 up
#  sudo ip addr add 10.121.12.128/16 dev eno1
#  sudo ip route add default via 10.121.254.254
#else
#  #jupyter notebook --ip $IP
#fi
export PS1="[\u@Δ $IP \W]"
#export IFS=$'\n'
export LD_LIBRARY_PATH=$HOME/jre1.8.0_411/lib/amd64/jli:$HOME/jdk-22/lib:/usr/lib:$HOME/sslINS/lib64:$LD_LIBRARY_PATH
PATH=$HOME/jdk-22/bin/:$HOME/rangerINS/bin:"/home/josh/.cache/pypoetry/virtualenvs/medset-qcpfaqsP-py3.11/bin:/home/josh/.cache/pypoetry/virtualenvs/medset-qcpfaqsP-py3.11/bin:/home/josh/chromium/chrome-linux:/home/josh/nvimINS/bin::/home/josh/pythnINS/bin:/home/josh/PyUtils:/home/josh/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/bin:/usr/bin/site_perl:/usr/bin/vendor_perl:/usr/bin/core_perl:/usr/lib/rustup/bin:/home/josh/.vimpkg/bin:/home/josh/.vimpkg/bin"
export PATH=$HOME/jre1.8.0_411/bin:$PATH
#$HOME/dbeaver/jre/bin/:
PROMPT_COMMAND='echo -ne "\033]0;Δ ${IP}\007"'
export PYTHONPATH=$HOME/devSys/bdcMNPL:$PYTHONPATH
export QT_SCALE_FACTOR=1
