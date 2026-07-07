const API = "http://localhost:5000";
let nodeStopped = false;

// Exibe notificações temporárias na interface do usuário
function showToast(message) {
    const container = document.getElementById("toast-container");
    const toast = document.createElement("div");
    toast.className = "toast";
    toast.innerText = message;
    container.appendChild(toast);
    setTimeout(() => toast.remove(), 4000);
}

// Carrega e renderiza o estado atual das réplicas do cluster
async function loadReplicaStatus() {
    try {
        const res = await fetch(`${API}/replica-status`);
        if (!res.ok) throw new Error();
        const data = await res.json();

        const container = document.getElementById("cluster-container");
        container.innerHTML = "";

        (data.members || []).forEach(node => {
            const div = document.createElement("div");
            let stateClass = "node-down";

            switch (node.state) {
                case "PRIMARY": stateClass = "node-primary"; break;
                case "SECONDARY": stateClass = "node-secondary"; break;
                case "ARBITER": stateClass = "node-arbiter"; break;
            }

            div.className = `node ${stateClass}`;
            div.innerHTML = `
                <div class="node-title">${node.name}</div>
                <span class="node-badge">${node.state}</span>
                <div class="node-status">
                    Status: ${node.health === 1 ? "Online" : "Offline"}
                </div>
            `;
            container.appendChild(div);
        });
    } catch (err) {
        console.error("Erro ao carregar cluster:", err);
    }
}

// Busca a lista de livros cadastrados e atualiza a tabela
async function loadBooks() {
    try {
        const res = await fetch(`${API}/books`);
        if (!res.ok) throw new Error();
        
        const responseJson = await res.json(); // Renomeado para evitar confusão

        const table = document.getElementById("books-table");
        table.innerHTML = "";

        // Acessa estritamente a chave "data" enviada pelo Flask
        const booksList = responseJson.data || [];
        
        if (booksList.length === 0) {
            table.innerHTML = `<tr><td colspan="3" style="text-align:center; color:var(--text-muted);">Nenhum livro cadastrado.</td></tr>`;
            return;
        }

        booksList.forEach(book => {
            const row = document.createElement("tr");
            row.innerHTML = `
                <td><strong>${book.title ?? ""}</strong></td>
                <td>${book.author ?? ""}</td>
                <td>${book.year ?? ""}</td>
            `;
            table.appendChild(row);
        });
    } catch (err) {
        console.error("Erro ao carregar livros:", err);
    }
}

// Envia os dados do formulário para cadastrar um novo livro
async function addBook() {
    const titleInput = document.getElementById("title");
    const authorInput = document.getElementById("author");
    const yearInput = document.getElementById("year");

    const book = {
        title: titleInput.value.trim(),
        author: authorInput.value.trim(),
        year: parseInt(yearInput.value)
    };

    try {
        const response = await fetch(`${API}/books`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(book)
        });

        if (!response.ok) throw new Error();

        titleInput.value = "";
        authorInput.value = "";
        yearInput.value = "";

        showToast("Livro cadastrado com sucesso.");
        await loadBooks();
    } catch (err) {
        showToast("Erro ao cadastrar livro.");
    }
}

// Executa e gerencia a simulação de failover no nó primário
async function toggleFailover() {
    const button = document.getElementById("failover-btn");
    if (button) button.disabled = true;

    try {
        showToast("Executando comando de Failover...");
        const response = await fetch(`${API}/failover`, { method: "POST" });
        if (!response.ok) throw new Error();

        nodeStopped = !nodeStopped;

        if (button) {
            button.innerText = nodeStopped ? "Restaurar Servidor" : "Simular Falha do Primário";
            button.className = nodeStopped ? "btn btn-primary" : "btn btn-danger";
        }

        showToast("Aguardando nova eleição do Cluster (5s)...");
        setTimeout(async () => {
            await refresh();
            if (button) button.disabled = false;
        }, 5000);

    } catch (err) {
        showToast("Falha critica ao executar failover.");
        if (button) button.disabled = false;
    }
}

// Executa a atualização síncrona de todos os componentes da tela
async function refresh() {
    await Promise.all([loadReplicaStatus(), loadBooks()]);
}

// Configuração de rotinas de inicialização e atualização contínua
setInterval(refresh, 3000);
refresh();