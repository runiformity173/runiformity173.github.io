fetch('/sharedScripts/navbar.html')
  .then(response => {
    if (!response.ok) throw new Error("Couldn't fetch navbar");
    return response.text();
  })
  .then(html => {
    const temp = document.createElement("div");
    document.body.prepend(temp);
    temp.outerHTML = html;
  })
  .catch(error => console.error('Error loading HTML:', error));