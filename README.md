# ![](docs/favicon.ico) NosTracker
A website dedicated to collecting information from the nostr network.

[website](https://marcodpt.github.io/nostracker/)

## ❤️ Features
 - A website equivalent to caniuse for nostr NIPs.
 - Relevant information (stars, issues, license, last commit, etc.) and easy search.

## 📢 Add my repository.
Go to the
[data.json](https://github.com/marcodpt/nostracker/blob/main/data.json)
file.

And add the following object to the end of the array.

```json
{
  "gh": "owner/repo",
  "category": "clients|relays|libraries|tools|informations",
  "spec": []
}
```

For example, for the damus application it is filled in as follows:

```json
{
  "gh": "damus-io/damus",
  "category": "clients",
  "spec": [
    "NIP-01",
    "NIP-04",
    "NIP-08",
    "NIP-10",
    "NIP-12",
    "NIP-19",
    "NIP-21",
    "NIP-25",
    "NIP-42",
    "NIP-56"
  ]
}
```

After adding your repository, run the command
[check.py](https://github.com/marcodpt/nostracker/blob/main/check.py)
to perform a check:
```
./check.py
```

If applicable, edit instead of adding a new item.

Only open source repositories and pull requests from repository members will be
accepted.

In other cases, or if you need a new category, open an issue.

## 💻 Development
The only requirement is having Python 3 installed
(no need to set up an environment or import any packages).

### Localhost
To serve the site on [localhost](http://localhost:8000/)
in a development environment, use the command:
```
python3 -m http.server --directory docs/
```

### Import
To import data from the repositories listed in
[data.json](https://github.com/marcodpt/nostracker/blob/main/data.json),
you must add a `token.json` file:
```json
{
  "gh": "GITHUB_API_TOKEN"
}
```
Otherwise, data importation will be limited to a few repositories.
The file is protected from being accidentally indexed in Git, as shown in
[.gitignore](https://github.com/marcodpt/nostracker/blob/main/.gitignore).

Then, execute the
[import.py](https://github.com/marcodpt/nostracker/blob/main/import.py)
command, which updates the [website](https://marcodpt.github.io/nostracker/)
`Last built` date in the
[index.html](https://github.com/marcodpt/nostracker/blob/main/docs/index.html)
file and generates the
[data.js](https://github.com/marcodpt/nostracker/blob/main/docs/data.js) and
[spec.js](https://github.com/marcodpt/nostracker/blob/main/docs/spec.js) files.

```
./import.py
```

### Spec
The [spec.json](https://github.com/marcodpt/nostracker/blob/main/spec.json)
file contains the supported specifications, and the consistency of
[data.json](https://github.com/marcodpt/nostracker/blob/main/data.json)
is tested using the
[check.py](https://github.com/marcodpt/nostracker/blob/main/check.py)
executable.

It also serves as a basis for generating
[spec.js](https://github.com/marcodpt/nostracker/blob/main/docs/spec.js),
which loads additional information about the specifications into the
[website](https://marcodpt.github.io/nostracker/).

### Crawler
The [crawler.py](https://github.com/marcodpt/nostracker/blob/main/crawler.py)
script searches the
[Awesome Nostr](https://github.com/aljazceru/awesome-nostr/blob/main/README.md)
list for links that might be relevant for me to expand the
[data.json](https://github.com/marcodpt/nostracker/blob/main/data.json) file:

```
./crawler.py | grep github
```

### Render
```
sudo apt install python3-jinja2
```

### SPA
The [app.js](https://github.com/marcodpt/nostracker/blob/main/docs/app.js) file
configures the routes for the SPA, which uses a framework I created called
[Merlin](https://github.com/marcodpt/merlin).

I believe [Merlin](https://github.com/marcodpt/merlin) aligns very well with
application development on Nostr, due to its radical simplicity and the fact
that everything is done within the browser, with no build steps required.

The
[index.html](https://github.com/marcodpt/nostracker/blob/main/docs/index.html)
file contains the views used in the SPA's routes;
it employs a template engine I created called
[Tint](https://github.com/marcodpt/tint), which is incorporated into
[Merlin](https://github.com/marcodpt/merlin).

I really like [Tint’s](https://marcodpt.github.io/tint/syntax/intro.html) syntax because it is
extremely intuitive, contains only the bare minimum of logic and features,
and avoids repetition.

## 🔧 TODO
 - Add information about archived repositories.
 - Add the version of each repository.
 - Add contributors to each repository.
 - Sort and Filter funcionalities. 
 - Enable other git hosts like
[gitlab](https://about.gitlab.com/),
[codeberg](https://codeberg.org/),
[sourcehut](https://sourcehut.org/),
etc.
 - NIPs JSON Schema
 - Integration of the website into the nostr network.
 - Enable comments through nostr.
 - Enable feeds through nostr.
 - Create a blog interviewing developers.

## 🤝 Contributing
It's a very simple project.
Any contribution, any feedback is greatly appreciated.

## ⭐ Support
If this project was useful to you, consider giving it a star on github,
it's a way to increase evidence and attract more contributors.

## 🙏 Acknowledgment
This work would not be possible if it were not for these related projects:
 - [Nostr](https://github.com/nostr-protocol/nostr)
 - [NIPs](https://github.com/nostr-protocol/nips)
 - [Awesome Nostr](https://github.com/aljazceru/awesome-nostr)
 - [Merlin](https://github.com/marcodpt/merlin)
 - [Tint](https://github.com/marcodpt/tint)

A huge thank you to all the people who contributed to these projects.
