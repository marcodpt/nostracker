import {spa} from 'https://cdn.jsdelivr.net/gh/marcodpt/merlin/index.min.js'

const taxonomies = {
  'category': {},
  'language': {},
  'license': {},
  'nips': {},
  'tags': {}
}

Object.keys(taxonomies).forEach(key => {
  var T = {}
  data.forEach(repo => {
    const K = repo[key] instanceof Array ? repo[key] : [repo[key]]
    K.filter(k => k).forEach(k => {
      if (!T[k]) {
        T[k] = 0
      }
      T[k] += 1
    })
  })
  T = Object.keys(T).map(k => ({
    title: k,
    description: '',
    href: `#/${key}/${k}`,
    count: T[k]
  }))
  taxonomies[key] = T.toSorted((a, b) =>
    a.title.localeCompare(b.title, "en", { sensitivity: "base" })
  )
})

const viewList = document.getElementById('view-list')
const viewRepo = document.getElementById('view-repo')
spa({
  node: document.body.querySelector('main'),
  routes: {
    '*': {
      template: viewList,
      init: () => ({
        icon: 'fa-solid fa-circle-nodes',
        title: document.querySelector('title').textContent,
        description: document.querySelector('meta[name=description]').content,
        items: taxonomies.category
      })
    },
    '/languages': {
      template: viewList,
      init: () => ({
        icon: '',
        title: document.querySelector('a.nav-link[href="#/languages"]').textContent,
        description: "",
        items: taxonomies.language
      })
    },
    '/licenses': {
      template: viewList,
      init: () => ({
        icon: '',
        title: document.querySelector('a.nav-link[href="#/licenses"]').textContent,
        description: "",
        items: taxonomies.license
      })
    },
    '/nips': {
      template: viewList,
      init: () => ({
        icon: '',
        title: document.querySelector('a.nav-link[href="#/nips"]').textContent,
        description: "",
        items: taxonomies.nips
      })
    },
    '/tags': {
      template: viewList,
      init: () => ({
        icon: '',
        title: document.querySelector('a.nav-link[href="#/tags"]').textContent,
        description: "",
        items: taxonomies.tags
      })
    },
    '/category/:key': {
      template: viewRepo,
      init: ({Params}) => ({
        title: Params.key,
        repos: data
          .filter(({category}) => category == Params.key)
          .toSorted((a, b) => b.stars - a.stars)
      })
    },
    '/language/:key': {
      template: viewRepo,
      init: ({Params}) => ({
        title: Params.key,
        repos: data
          .filter(({language}) => language == Params.key)
          .toSorted((a, b) => b.stars - a.stars)
      })
    },
    '/license/:key': {
      template: viewRepo,
      init: ({Params}) => ({
        title: Params.key,
        repos: data
          .filter(({license}) => license == Params.key)
          .toSorted((a, b) => b.stars - a.stars)
      })
    },
    '/nips/:key': {
      template: viewRepo,
      init: ({Params}) => ({
        title: Params.key,
        repos: data
          .filter(({nips}) => nips.includes(Params.key))
          .toSorted((a, b) => b.stars - a.stars)
      })
    },
    '/tags/:key': {
      template: viewRepo,
      init: ({Params}) => ({
        title: Params.key,
        repos: data
          .filter(({tags}) => tags.includes(Params.key))
          .toSorted((a, b) => b.stars - a.stars)
      })
    }
  }
})
