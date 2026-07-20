async function loadOpportunities() {

    const response = await fetch(
        "/api/ai-agent/opportunities/"
    );

    const data = await response.json();

    renderOpportunities(
        data.opportunities
    );
}
function renderOpportunities(
    opportunities
) {

    const container = document
        .getElementById(
            "opportunity-list"
        );

    container.innerHTML = "";

    opportunities.forEach(
        opportunity => {

            const card = document
                .createElement(
                    "div"
                );

            card.className =
                "opportunity-card";

            card.innerHTML = `

                <h3>
                    ${opportunity.pair}
                </h3>

                <p>
                    Signal:
                    ${opportunity.direction}
                </p>

                <p>
                    Score:
                    ${opportunity.score}/100
                </p>

                <p>
                    Status:
                    ${opportunity.label}
                </p>

            `;

            container.appendChild(
                card
            );

        }
    );

}