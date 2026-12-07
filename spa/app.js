import {app} from "https://cdn.jsdelivr.net/gh/marcodpt/merlin/index.min.js"

app({
  node: document.body.querySelector('main'),
  routes: {
    '*': {
      template: document.getElementById('view-home'),
      init: [{
        title: document.querySelector("title").textContent
      }]
    }
  }
})
