# Pseudo-criterio de elección
if monthly_tokens > 50_000_000 and team_has_mlops:
    deploy_aks_with_slm()
elif latency_p99 < 800ms_required:
    use_aoai_ptu()
else:
    use_aoai_paygo()