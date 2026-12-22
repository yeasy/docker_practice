## Contributing

Choose an existing [issue](https://github.com/yeasy/docker_practice/issues), or open a new one that describes the change. Leave a comment to say that you plan to work on it so that others do not duplicate the effort.

[Fork the repository](https://github.com/yeasy/docker_practice/fork) on GitHub, clone your fork, and configure your Git identity. The commands below use `docker_user` as the account name.

```bash
$ git clone git@github.com:docker_user/docker_practice.git

$ cd docker_practice
```

Commit your changes and push them to your fork. Include the issue number and a description of the change in your commit message.

```bash
# Update the content

$ git commit -a -s

# Example commit message: "Fix issue #235: correct the installation path"

$ git push
```

[Open a pull request](https://github.com/yeasy/docker_practice/pulls) on GitHub and wait for a maintainer to review it.

Keep your fork in sync with the upstream repository. Add the remote only once. You need to force-push after a rebase, so check first that you will not overwrite someone else’s changes.

```bash
$ git remote add upstream https://github.com/yeasy/docker_practice

$ git fetch upstream

$ git rebase upstream/master

$ git push --force-with-lease origin master
```

## Style Guide

The Chinese edition follows the [Chinese Copywriting Guidelines](https://github.com/mzlogin/chinese-copywriting-guidelines).
