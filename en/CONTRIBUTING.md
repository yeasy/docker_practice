## Contributing

Choose an existing [issue](https://github.com/yeasy/docker_practice/issues) or open a new one. Assign it to yourself. See [issue #235](https://github.com/yeasy/docker_practice/issues/235) for an example.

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

[Open a pull request](https://github.com/yeasy/docker_practice/pulls), add the relevant labels, and request a review from a maintainer.

Keep your fork in sync with the upstream repository. Add the remote once. Before force-pushing, check that you will not overwrite someone else’s changes.

```bash
$ git remote add upstream https://github.com/yeasy/docker_practice

$ git fetch upstream

$ git rebase upstream/master

$ git push -f origin master
```

## Style Guide

The Chinese edition follows the [Chinese Copywriting Guidelines](https://github.com/mzlogin/chinese-copywriting-guidelines).
