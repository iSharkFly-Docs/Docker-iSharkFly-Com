---
title: 命令补全
description: 设置 shell 以获取 Docker 命令和标志的自动补全
---

# 命令补全

您可以使用 `docker completion` 命令为 Docker CLI 生成 shell 补全脚本。补全脚本可以在您在终端中输入时按 `<Tab>` 键时，为命令、标志和 Docker 对象（如容器和卷名称）提供单词补全功能。

您可以为以下 shell 生成补全脚本：

- [Bash](#bash)
- [Zsh](#zsh)
- [fish](#fish)

## Bash

要在 Bash 中获得 Docker CLI 补全功能，您首先需要安装 `bash-completion` 包，该包包含许多用于 shell 补全的 Bash 函数。

```bash
# 使用 APT 安装：
sudo apt install bash-completion

# 使用 Homebrew 安装（Bash 版本 4 或更高版本）：
brew install bash-completion@2
# 使用 Homebrew 安装较旧版本的 Bash：
brew install bash-completion

# 使用 pacman 安装：
sudo pacman -S bash-completion
```

安装 `bash-completion` 后，在您的 shell 配置文件中引用该脚本（在此示例中为 `.bashrc`）：

```bash
# 在 Linux 上：
cat <<EOT >> ~/.bashrc
if [ -f /etc/bash_completion ]; then
    . /etc/bash_completion
fi
EOT

# 在 macOS 上 / 使用 Homebrew：
cat <<EOT >> ~/.bash_profile
[[ -r "$(brew --prefix)/etc/profile.d/bash_completion.sh" ]] && . "$(brew --prefix)/etc/profile.d/bash_completion.sh"
EOT
```

然后重新加载您的 shell 配置：

```console
$ source ~/.bashrc
```

现在您可以使用 `docker completion` 命令生成 Bash 补全脚本：

```console
$ mkdir -p ~/.local/share/bash-completion/completions
$ docker completion bash > ~/.local/share/bash-completion/completions/docker
```

## Zsh

Zsh [补全系统](http://zsh.sourceforge.net/Doc/Release/Completion-System.html)会自动处理，只要可以使用 `FPATH` 引用补全脚本。

如果您使用 Oh My Zsh，可以将补全脚本存储在 `~/.oh-my-zsh/completions` 目录中，无需修改 `~/.zshrc` 即可安装补全功能。

```console
$ mkdir -p ~/.oh-my-zsh/completions
$ docker completion zsh > ~/.oh-my-zsh/completions/_docker
```

如果您不使用 Oh My Zsh，请将补全脚本存储在您选择的目录中，并在 `.zshrc` 中将该目录添加到 `FPATH`。

```console
$ mkdir -p ~/.docker/completions
$ docker completion zsh > ~/.docker/completions/_docker
```

```console
$ cat <<"EOT" >> ~/.zshrc
FPATH="$HOME/.docker/completions:$FPATH"
autoload -Uz compinit
compinit
EOT
```

## Fish

fish shell 原生支持[补全系统](https://fishshell.com/docs/current/#tab-completion)。要激活 Docker 命令的补全功能，请将补全脚本复制或符号链接到您的 fish shell 的 `completions/` 目录：

```console
$ mkdir -p ~/.config/fish/completions
$ docker completion fish > ~/.config/fish/completions/docker.fish
```
