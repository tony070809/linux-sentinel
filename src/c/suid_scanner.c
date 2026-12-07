#define _DEFAULT_SOURCE

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/types.h>
#include <sys/stat.h>
#include <dirent.h>
#include <unistd.h>

void check_suid(const char *path)
{
    struct stat file_info;

    if (lstat(path, &file_info) == -1)
    {
        perror("lstat");
        return;
    }

    if (S_ISREG(file_info.st_mode) && (file_info.st_mode & S_ISUID))
    {
        printf("[SUID] %s\n", path);
    }
}

void scan_directory(const char *path)
{
    DIR *directory = opendir(path);

    if (directory == NULL)
    {
        perror(path);
        return;
    }

    struct dirent *entry;

    while ((entry = readdir(directory)) != NULL)
    {
        if (strcmp(entry->d_name, ".") == 0 ||
            strcmp(entry->d_name, "..") == 0)
        {
            continue;
        }

        char full_path[4096];

int result =  snprintf(full_path, sizeof(full_path), "%s/%s",
                 path, entry->d_name);
if (result < 0 || (size_t)result >= sizeof(full_path))
{
fprintf(stderr, "[WARNING] Path too long: %s/%s\n",
path, entry->d_name);
continue;
}
        check_suid(full_path);

struct stat entry_info;

if (lstat(full_path, &entry_info) == 0 &&
S_ISDIR(entry_info.st_mode))

{
scan_directory(full_path);
}


}

    closedir(directory);
}

int main(int argc, char *argv[])
{
    if (argc != 2)
    {
        fprintf(stderr, "Usage: %s <directory>\n", argv[0]);
        return 1;
    }

    scan_directory(argv[1]);

    return 0;
}
