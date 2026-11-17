# Exercises

1. Try the command `echo $SHELL` to make sure that we are inside of a unix shell. it should output `/bin/bash` or `/usr/bin/zsh`.

    Yes it does!

2. What does the `-l` flag to `ls` do? Run `ls -l /` and examin the output. What do the first 10 characters of each line mean

    It stands for `--long` which will display the extended file metadata. 
    This is the definition for the first 10 characters:
    - Char 1: file type
    - Char 2-10: permissions
      Here there is `r`, `w`, and `x` which indicates the permission for read, write and execute. 
      - Owner permission
      - Group permission
      - Others permission

3. In the command `find ~/Downloads -type f -name "*.zip" -mtime + 30, the `*.zip` is a glob, what is a glob?

    A glob is a pattern that uses wildcard to match file names. Common glob characters are `*`, `?`, `[]`. Therefore regex are not always globs. 

4. What's the difference between `'single quotes'`, `"double quotes"`, and `` `backticks` ``. 

    Single quotes are fully literal, while double quotes are mostly literal but expansions can happen, finally backticks are for command substitution.

5. The shell has three standard streams: stdin(0), stdout(1), and stderr(2) Run `ls /nonexistent /tmp` and redirect stdout to one file and stderr to another. 

    we can use `ls /nonexixtent /tmp >file1 2>file2` which will write the stdout to file1 and write the stderr to file2.

6. `$?` holds the exit status of the last command (0=success). `&&` runs the exst command only if the previous succeeded. `||` runs it only if the previous failed. Write a one-liner that creates `/tmp/mydir` only if it doesn;t already exist.

    ```{bash}
    [ -d /tmp/mydir ] || mkdir /tmp/mydir
    ```

7. Why does `cd` have to be built into the shell itself rather than a standlone program? (Hint: think about what a child process can and cannot affect its parent.)

    since `cd` require it to change the parent process's current working directory, it needs to be buit into the shell. If it were a standalone program, then shell will do a fork and create a child, which will change the cwd of the child process, but not the parent process. 

8. Write a script that takes a filename as an argument ($1) and checks whether the file exists using `test -f` or `[ -f ... ]`. it should print different messages depending on whether the file exists.

    ```{bash}
    #!/bin/bash

    if [ $# -ne 1 ]; then
        echo "Usage: $0 filename" >&2
        exit 2
    fi

    file=$1

    if [ -f "$file" ]; then
        echo "$file exists"
    else
        echo "$file does not exist"
    fi
    ```
    Script: [08_checkfile.sh](08_checkfile.sh)

    And we run it with
    ```{bash}
    # give execute access
    chmod +x 08_checkfile.sh

    # run the script
    ./08_checkfile.sh [file path]
    ```

9. Save the script from the previous exercise to a file. Try running it with `.check.sh`. What happens? Now run chmod +x check.sh and try again. Why is this step necessary? (Hint: look at ls -l check.sh before and after the chmod.)

    This is essential since the file initaly does not have execute access, which means it is unable to run. `chmod +x` give the file execute access, enabling us to run the file. 

10. What happens if you add -x to the `set` flags in a script? try it with a simple script and observe the output.

    it shows what commands are executed inside of the script. `-x` turns on trace mode which will show the trace outputs(what bash is about to run). This can really help while debugging since we can pinpoint on which line the error happens. 

11. Write a command that copies a file to a backup with today's date in the filename (e.g., `notes.txt` -> `notes_2026_01_12.txt`).

    ```{bash}
    #!/bin/bash

    if [ $# -eq 0 ]; then
        echo "No files given as argument" >&2
        exit 2
    fi

    today=$(date +%F)

    for file in "$@"; do
        if [ -f "$file" ]; then 
            base="${file%.*}"
            ext="${file##*.}"
            cat "$file" > "$base-$today.$ext"
        else echo "$file does not exist" >&2
        fi
    done
    ```
    Script: [11_backup.sh](11_backup.sh)

12. Modify the flaky test script from the lecture to accept the test command as an argument instead of hardcoding `cargo test my_test`. (Hint: $1 or $@)

    Script: [12_test.sh](12_test.sh)

13. Use pipes to find the 5 most common file extensions in your home directory. (Hint: combine find, grep or sed or awk, sort, uniq - c, and head)

    ```{bash}
    find ~ -type f -name "?*.*" \       # find files in the home directory
    | sed -E 's/.*\.([^.]*)$/\1/' \     # take the extensions
    | sort \| uniq -c \                 # count each extention occurence
    | sort -nr \                        # sort the results
    | head -n 10                        # show the top 10
    ```

14. `xargs` converts lines from stdin into command arguments. Use `find` and `xargs` togeter (not `find -exec`) to find all .sh files in a directory and count the lines in each with `wc -l`. Bonus: make it handle filenames with spaces.

    ```{bash}
    find . -type f -name "*.sh" -print0 \   # find the .sh files
    | xargs -0 wc -l                        # count them
    ```

15. Use `curl` to fetch the HTML of the course website (`https://missing.csail.mit.edu/`) and pipe it to `grep` to count how many lectures are listed.

    ```{bash}
    curl -s https://missing.csail.mit.edu/ \    # take the website html
    | rg 'href="/20\d\d\/[^"]' \                # filter the lines with the course pattern
    | wc -l                                     # calculate the lines
    ```

16. `jq` is a powerful tool for processing JSON data. Fetch the sample data at `https://microsoftedge.github.io/Demos/json-dummy-data/64KB.json` with `curl` and use `jq` to extract just the names of people whose version is greater than 6.

    ```{bash}
    curl https://microsoftedge.github.io/Demos/json-dummy-data/64KB.json \      # take the html from the url
    | jq -r '.[] | select(.version > 6) | .name'                                # select the names with version above 6   
    ```

17. `awk` can filter lines based on column values and manipulate output. For example, `awk '$3 ~ /pattern/ {$4=""; print}'` prints only lines where the third column matches `pattern`, while omitting the fourth column. Write an `awk` command that prints only lines where the second column is greater than 100, and swaps the first and third column. Test with `printf 'a 50 x\nb 150 y\nc 200 z\n'`

    ```{bash}
    printf 'a 50 x\nb 150 y\nc 200 z\n' \   # the input
    | awk '$2>100 {print $3, $2, $1}'       # filter and reorder columns
    ```

18. Dissect the SSH log pipeline from the lecture, what does each step do? Then build something similar to find your most-used shell commands from `~/.bash_history` or `~/.zsh_history`.

    ```{bash}
    ssh myserver 'journalctl -u sshd -b-1 \                             # connect to the ssh server and take the logs
    | grep "Disconnected from"' \                                       # find lines that have the disconnect
    | sed -E 's/.*Disconnected from .* user (.*) [^ ]+ port.*/\1/' \    # take the user names
    | sort | uniq -c \                                                  # count the unique values
    | sort -nk1,1 | tail -n10 \                                         # sort them and show the top 10
    | awk '{print $2}' | paste -sd                                      # print it
    ```

    my version
    ```{bash}
    at ~/.bash_history \                # see the history
    | sed -E 's/([^\s]*)\s.*/\1/' \     # take the first word
    | sort | uniq -c \                  # count unique values
    | sort -nr \                        # sort them
    | head -n 10                        # show the top 10
    ```