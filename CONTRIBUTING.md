## 如何贡献

选择一个已有的 [Issue](https://github.com/yeasy/docker_practice/issues)，或创建新的 Issue 说明要修改的内容，并留言告知你准备处理，以免重复工作。

在 GitHub 上将项目 [`fork`](https://github.com/yeasy/docker_practice/fork) 到自己的账户下，然后 `clone` 到本地，并设置 Git 用户信息。以下命令以账户名 `docker_user` 为例。

```bash
$ git clone git@github.com:docker_user/docker_practice.git

$ cd docker_practice
```

修改内容后提交，并推送到自己的仓库。提交消息应包含对应的 Issue 号和修改说明。

```bash
# 修改内容

$ git commit -a -s

# 提交消息示例：Fix issue #235: correct the installation path

$ git push
```

在 GitHub 上[提交 Pull Request](https://github.com/yeasy/docker_practice/pulls)，等待维护者审阅。

定期将上游仓库的更新同步到自己的仓库，其中添加 `upstream` 的命令只需执行一次。变基后需要强制推送，推送前应确认不会覆盖他人的提交。

```bash
$ git remote add upstream https://github.com/yeasy/docker_practice

$ git fetch upstream

$ git rebase upstream/master

$ git push --force-with-lease origin master
```

## 排版规范

本书遵循[中文文案排版指北](https://github.com/mzlogin/chinese-copywriting-guidelines)。
