
if [ -z $1 ]; then
  echo "Please provide a valid hostname as an argument."
  exit 1
fi


hostname_value=$(hostname)
echo $hostname_value  > $1
echo "The hostname of this machine is: $hostname_value"

