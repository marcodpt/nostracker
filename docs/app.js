import {spa} from 'https://cdn.jsdelivr.net/gh/marcodpt/merlin/index.min.js'

const taxonomies = {
  'category': {},
  'language': {},
  'license': {},
  'spec': {},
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
    description: key == 'spec' ? spec[k] : '',
    href: `#/${key}/${k}`,
    count: T[k]
  }))
  taxonomies[key] = T.toSorted((a, b) =>
    a.title.localeCompare(b.title, "en", { sensitivity: "base" })
  )
})

const viewList = document.getElementById('view-list')
const viewRepo = document.getElementById('view-repo')
const getNavLink = path => {
  const link = document.querySelector('a.nav-link[href="#/'+path+'"]')
  const icon = link.querySelector('i')
  return {
    icon: icon ? icon.getAttribute('class') : '',
    title: link.textContent,
    description: link.title
  }
}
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
        ...getNavLink('languages'),
        items: taxonomies.language
      })
    },
    '/licenses': {
      template: viewList,
      init: () => ({
        ...getNavLink('licenses'),
        items: taxonomies.license
      })
    },
    '/spec': {
      template: viewList,
      init: () => ({
        ...getNavLink('spec'),
        items: taxonomies.spec
      })
    },
    '/tags': {
      template: viewList,
      init: () => ({
        ...getNavLink('tags'),
        items: taxonomies.tags
      })
    },
    '/:prop/:key': {
      template: viewRepo,
      init: ({Params}) => {
        var icon = ''
        if (Params.prop == 'language') {
          icon = getNavLink('languages').icon
        } else if (Params.prop == 'license') {
          icon = getNavLink('licenses').icon
        } else if (Params.prop == 'spec') {
          icon = getNavLink('spec').icon
        } else if (Params.prop == 'tags') {
          icon = getNavLink('tags').icon
        }
        return {
          icon,
          title: Params.key,
          repos: data
            .filter((repo) => repo[Params.prop] instanceof Array ?
              repo[Params.prop].includes(Params.key) :
              repo[Params.prop] == Params.key
            )
            .toSorted((a, b) => b.stars - a.stars)
        }
      }
    }
  }
})
