// Comportamentos do protótipo (sem servidor): abas, menu recolhível, seleção com soma, janelas e avisos.
(function () {
  var raiz = document.documentElement;
  try {
    var salvo = localStorage.getItem("menu");
    if (salvo) raiz.dataset.menu = salvo;
  } catch (e) { /* sem armazenamento: o menu abre aberto */ }

  function formata(valor) {
    return valor.toLocaleString("pt-BR", { style: "currency", currency: "BRL" });
  }

  function avisa(texto) {
    var caixa = document.getElementById("aviso");
    if (!caixa) return;
    caixa.querySelector("[data-aviso-texto]").textContent = texto;
    caixa.hidden = false;
    clearTimeout(avisa.tempo);
    avisa.tempo = setTimeout(function () { caixa.hidden = true; }, 3500);
  }

  function ativaAba(aba) {
    var grupo = aba.closest("[data-abas]");
    grupo.querySelectorAll("[data-aba]").forEach(function (a) {
      var ativa = a === aba;
      a.classList.toggle("tab-active", ativa);
      a.classList.toggle("font-semibold", ativa);
    });
    document.querySelectorAll("[data-painel]").forEach(function (p) {
      p.hidden = p.dataset.painel !== aba.dataset.aba;
    });
  }

  function atualizaSelecao() {
    var marcados = document.querySelectorAll("[data-linha]:checked");
    var soma = 0;
    marcados.forEach(function (c) { soma += parseFloat(c.dataset.valor); });
    var texto = marcados.length
      ? marcados.length + (marcados.length === 1 ? " título selecionado · " : " títulos selecionados · ") + formata(soma)
      : "Nenhum título selecionado";
    document.querySelectorAll("[data-selecao]").forEach(function (s) { s.textContent = texto; });
  }

  // Encontro de contas: soma de cada lado, valor compensado (o menor) e saldo.
  function atualizaEncontro() {
    var receber = 0, pagar = 0;
    document.querySelectorAll("[data-encontro]:checked").forEach(function (c) {
      if (c.dataset.encontro === "receber") receber += parseFloat(c.dataset.valor);
      else pagar += parseFloat(c.dataset.valor);
    });
    var saldo = Math.abs(receber - pagar);
    var lado = receber > pagar ? " a receber (título novo a receber)" : " a pagar (título novo a pagar)";
    function mostra(nome, texto) {
      document.querySelectorAll("[data-" + nome + "]").forEach(function (e) { e.textContent = texto; });
    }
    mostra("soma-receber", formata(receber));
    mostra("soma-pagar", formata(pagar));
    mostra("compensado", formata(Math.min(receber, pagar)));
    mostra("saldo", saldo ? formata(saldo) + lado : "sem saldo: os dois lados se compensam por inteiro");
  }

  document.addEventListener("click", function (ev) {
    var aba = ev.target.closest("[data-aba]");
    if (aba) { ev.preventDefault(); ativaAba(aba); return; }
    if (ev.target.closest("[data-recolher-menu]")) {
      raiz.dataset.menu = raiz.dataset.menu === "recolhido" ? "aberto" : "recolhido";
      try { localStorage.setItem("menu", raiz.dataset.menu); } catch (e) { /* ignora */ }
      return;
    }
    var abrir = ev.target.closest("[data-abrir]");
    if (abrir) { document.getElementById(abrir.dataset.abrir).showModal(); return; }
    var aviso = ev.target.closest("[data-aviso]");
    if (aviso) avisa(aviso.dataset.aviso);
  });

  document.addEventListener("change", function (ev) {
    if (ev.target.matches("[data-selecionar-todos]")) {
      document.querySelectorAll("[data-linha]").forEach(function (c) { c.checked = ev.target.checked; });
    }
    if (ev.target.matches("[data-linha], [data-selecionar-todos]")) atualizaSelecao();
    if (ev.target.matches("[data-encontro]")) atualizaEncontro();
    if (ev.target.matches("[data-mostra]")) document.getElementById(ev.target.dataset.mostra).hidden = !ev.target.checked;
  });

  document.addEventListener("keydown", function (ev) {
    if (ev.altKey && /^[1-9]$/.test(ev.key)) {
      var abas = document.querySelectorAll("[data-abas] [data-aba]");
      var alvo = abas[parseInt(ev.key, 10) - 1];
      if (alvo) { ev.preventDefault(); ativaAba(alvo); }
    }
    if (ev.key === "F8" || ev.key === "F10") {
      ev.preventDefault();
      var alvoF8 = document.querySelector("[data-f8]");
      if (ev.key === "F8" && alvoF8) {
        document.getElementById(alvoF8.dataset.f8).showModal();
      } else if (ev.key === "F8" && document.getElementById("modal-baixa")) {
        document.getElementById("modal-baixa").showModal();
      } else {
        avisa("No protótipo, nada é gravado.");
      }
    }
  });

  if (document.querySelector("[data-encontro]")) atualizaEncontro();
})();
