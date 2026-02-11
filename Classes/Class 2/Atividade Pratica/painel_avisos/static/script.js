function carregarDados() {
    // Define a função carregarDados.
    // Essa função será chamada quando o usuário clicar no botão da página.

    fetch("/api/avisos")
    // Realiza uma requisição HTTP para o endereço /api/avisos.
    // Esse endereço aponta para a API Flask que está rodando no backend.
    // Por padrão, o método utilizado pelo fetch é o GET.

        .then(response => response.json())
        // O método then recebe a resposta da requisição HTTP.
        // A função response.json() converte a resposta recebida
        // para o formato JSON, que pode ser manipulado pelo JavaScript.

        .then(dados => {
        // O segundo then recebe os dados já convertidos para JSON.
        // A variável dados passa a conter uma lista de objetos
        // enviados pela API Flask.

            const lista = document.getElementById("lista");
            // Busca no HTML o elemento que possui o id "lista".
            // Esse elemento é uma lista (<ul>) onde os dados serão exibidos.

            lista.innerHTML = "";
            // Limpa todo o conteúdo existente dentro da lista.
            // Isso evita que os dados sejam duplicados
            // caso o botão seja clicado mais de uma vez.

            dados.forEach(item => {
            // Percorre cada item presente na lista de dados recebida da API.
            // A variável item representa um objeto individual do JSON.

                const li = document.createElement("li");
                // Cria dinamicamente um novo elemento <li> (item de lista).

                li.innerHTML = `<strong>${item.titulo}</strong> - ${item.descricao}`;
                // Define o texto que será exibido dentro do <li>.
                // Aqui são usados os campos titulo e descricao do objeto JSON.

                lista.appendChild(li);
                // Adiciona o elemento <li> criado dentro da lista <ul> do HTML.
            });
        })
        .catch(error => {
            console.error("Erro ao carregar dados:", error);
            alert("Erro ao carregar os avisos!");
        });
}