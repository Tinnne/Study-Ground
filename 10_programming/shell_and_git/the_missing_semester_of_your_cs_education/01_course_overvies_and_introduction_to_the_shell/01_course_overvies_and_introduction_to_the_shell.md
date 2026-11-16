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

There is also `grep pattern file` which finds lines matching `pattern` in `file`. Here `pattern` is actually a regex which can be used for complex patterns. 

> `ripgrep` is the alternative of `grep` for a faster and more human-friendly alternative.

### The shell language (bash)

## Exercises
