
document.addEventListener("DOMContentLoaded", function () {
    const formularios = document.querySelectorAll(".form-excluir");

    formularios.forEach(function (formulario) {
        formulario.addEventListener("submit", function (evento) {
            const confirmado = window.confirm(
                "Tem certeza de que deseja excluir este serviço? Esta ação não poderá ser desfeita."
            );

            if (!confirmado) {
                evento.preventDefault();
            }
        });
    });
});
