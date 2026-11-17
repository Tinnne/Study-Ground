# Course Overview + Introduction to the Shell

## Topic 1: The Shell

### What is the shell

Computers have multiple interfaces for giving commands such as GUI (graphical user interfaces), voice interfaces, AR/VR. These are great for 80% of the use cases, since they cover most of a user's needs, however are limited on certain things. This is where the textual iterface, The Shell comes to play.

On Linux and MacOS the shell is usually bash (Bourne Again SHell). While on Windows it will likely be powershell. Since bash is the most widely used shell, this shell will be the main focus.

### Why should you care about it

The shell is not just usually much faster than clicking around, it is also more expresive since it is able to combine multiple programs. Additionally, it is also possible to automate nearly any task with the shell.

### Navigating in the shell

At the prompt we can type a command which will be interpreted by the shell.

```{bash}
date # returns the current datetime
> Mon Nov 16 12:34:56 +07 2026
```

We can also execute a command with arguments:

```{bash}
echo hello
> hello
```

If we want to provide an argument that contains spaces or other special character, we can use quote `'` or `"`, or escape the characters with `\` (`My\ Photos`)

#### man (manual)

One of the most important command when starting out is `man`, short for "manual" which will show more information about any command in the system. For example, `man date` will explain what `date` is and its arguments. Another ways is to use `--help` argument which will work on most commnnds.

#### cd (change directory)

`cs` or "change directory" is a bult in program. When we pass it a path, the path will becom the current working directory.

#### pwd

When unsure of the current working directory, we can run `pwd` which produce the current working directory.

> We can install `zoxide` to speedup `cd` ing, since it wil remember the frequently visited path.
>
> And `eza` for a more human-friendly `ls`

### What is available in the shell

if we do `echo $PATH` the shell with output which directproes the shell should search for programs when it is given a command. since it is usually on the `/bin` folder, we can do `ls /bin` to list out te folders inside of `/bin`. This will result in a lot of programs but some of the most impotant are:

- `cat file`  which prints out the contents of `file`
- `sort file`  which prints out the lines of `file` in a sorted order.
- `uniq file`  which prints out the unique lines of `file`
- `head file` and `tail file`  which prints out the first or last 5 lines of `file`

> `bat` can be used as alternative to `cat` for syntax highlighting and scrolling.

#### grep/ripgrep

There is also `grep pattern file` which finds lines matching `pattern` in `file`. Here `pattern` is actually a regex which can be used for complex patterns.

> `ripgrep` is the alternative of `grep` for a faster and more human-friendly alternative.

#### sed

Another useful tool is `sed` which is a programmatic file editor, which is able to make automated edits to files.

```{bash}
sed -i 's/pattern/replacement/g' file
```

which will replace all instances of `pattern` with `replacement` in `file`. `-i` indicates inline substitution, `s/` means we want to do substitution, and the training `/g` indicates replacing all occurence.

#### find

find will find files that match the conditions given on its arguments. For example:

```{bash}
# find ZIP files in download that are older than 30 days
find ~/Downloads -type f -name "*.zip" -mtime +30

# find files larger than 100M and list them
find ~ -type -size +100M -exec ls -lh {} \;

# find py files with TODO in them
find . -name "*.py" -exec grep -l "TODO" {} \;
```

> `fd` is an alternative of `find` with a more human friendly interface. 

#### awk

next is `awk` which is built for parsing files. The common use is to check certain part of data files with regular syntax. 

```{bash}
# print the second column of data in file
awk '{print $2}' file
```

Finally, we can put the all into one like this:

```{bash}
ssh myserver 'journalctl -u sshd -b-1 | grep "disconnected from"' \
  | sed -E 's/.*Disconnected from .* user (.*) [^ ]+ port.*/\1/' \
  | sort | uniq -c \
  | sort -nk1,1 | tail -n10 \
  | awk '{print $2}' | paste -sd,
```

which grabs ssh logs from a server, search for disconnect messages, extracts the username, and prints the top 10 username.

### The shell language (bash)

#### Pipes (`|`)

The previous example introduces pipes (`|`) which allows to make the output of the program before `|` as the input for the program after `|`. 

#### Redirects (`>`, `>>`, and `<`)

`>file` will redirect the output of the program into `file` instead of the terminal. `>>file` will append to `file` rather than overwrite it.

> We can use `tee` to do both print the output and write it to a file
>
> ```{bash}
> echo alpha | tee.txt | rg al
> ```

#### Conditionals (if)

```{bash}
if command1; then command2; command 3; fi
```
will execute `command1` and if it doesn't result in an error, will run `command2` and `command3`. 

```{}
if [ -f a.txt ]; then echo True; else echo false; fi
```

If we combine it with the test `[]` command, we can use it as a true false condition.

#### Loops (while & for)

```{bash}
# while
while command1; do command2; done

# for
for varname in a b c d; do command; done
```

#### scripts (.sh)

for long scripts, instead of writing then directly on prompt, write them into a `.sh` file.