# passgen

A small Windows command-line password generator using Python's secure secrets module.

Open Command Prompt in this folder, then run passgen for a 16-character password.

Examples: passgen 24 --symbols, passgen 18 --symbols --no-uppercase, and passgen --help.

The default password includes uppercase letters, lowercase letters, and numbers. The --symbols option adds symbols. Every chosen character type is guaranteed to appear at least once.

To use passgen from any folder later, add this folder to your Windows Path environment variable.

Open Environment variables -> Find a row called Path and click -> Click edit -> Click new then paste your folder path -> Click OK -> Click OK 

Close any CMD windows and open a new one to try

Type: passgen 24 --symbols