# Default config: local IRC server, three arms. Copy to NAME.py for more bots.
import fritz
from os import environ, pathsep

# arms are looked up in $PATH
environ["PATH"] += pathsep + "/usr/libexec/fritz/arsenal"
# arms inherit the environment at add_arm(); keep tell's store across restarts
environ["TELL_FILE"] = environ.get("FRITZ_STATE", ".") + "/tell.store"

fritz.add_arm("tell.pl",  ['chan_msg', 'priv_msg'])  # .tell nick message
fritz.add_arm("ascii.pl", ['chan_msg'])              # .ascii text (figlet)
fritz.add_arm("hate.pl",  ['chan_msg'])              # !hate thing

fritz.Fritz("127.0.0.1", "Fritz", ["#fritz"], port=6667, is_ssl=False)
