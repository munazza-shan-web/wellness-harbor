const search = document.querySelector('#article-search');
const panel = document.querySelector('#search-panel');
const results = document.querySelector('#search-results');
const cards = Array.from(document.querySelectorAll('[data-article]'));

if (search && panel && results && cards.length) {
  panel.hidden = false;

  const searchableCards = cards.map((card) => ({
    card,
    text: card.textContent.toLocaleLowerCase()
  }));

  function filterArticles() {
    const words = search.value.toLocaleLowerCase().trim().split(/\s+/).filter(Boolean);
    let matches = 0;

    for (const { card, text } of searchableCards) {
      const visible = words.every((word) => text.includes(word));
      card.hidden = !visible;
      if (visible) matches += 1;
    }

    results.textContent = matches === 0
      ? 'No articles found. Try a different term.'
      : `${matches} ${matches === 1 ? 'article' : 'articles'}`;
  }

  search.addEventListener('input', filterArticles);
  filterArticles();
}
