"""MatchMint CLI - Click-based command interface."""
import asyncio
import json
import click

import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from backend.services.pipeline import run_pipeline, load_sample_data, get_player


@click.group()
def cli():
    """MatchMint - AI matchmaking + reward balancing engine for GameFi PvP."""
    pass


@cli.command()
@click.argument("player_a_id")
@click.argument("player_b_id")
@click.option("--winner", "-w", default=None, help="Winner player ID")
def match(player_a_id: str, player_b_id: str, winner: str | None):
    """Analyze a match between two players."""
    click.echo(click.style("⚔️  MatchMint Match Analysis", fg="magenta", bold=True))
    click.echo("=" * 50)

    result = asyncio.run(run_pipeline(player_a_id, player_b_id, winner))
    report = result.match_report

    click.echo(f"\n🎮 {report.player_a.username} vs {report.player_b.username}")
    click.echo(f"📊 Fairness Score: {report.fairness_audit.fairness_score:.2f}")
    click.echo(f"📈 ELO Gap: {report.fairness_audit.elo_gap}")

    click.echo("\n📉 ELO Changes:")
    for elo in report.elo_results:
        sign = "+" if elo.elo_change >= 0 else ""
        click.echo(f"   {elo.player_id}: {elo.old_elo} → {elo.new_elo} ({sign}{elo.elo_change})")

    click.echo("\n💰 Rewards:")
    for reward in report.reward_results:
        flag = " ⚠️ EXPLOIT" if reward.exploit_flag else ""
        click.echo(f"   {reward.player_id}: {reward.total_reward} tokens{flag}")

    if report.fairness_audit.smurf_alert:
        click.echo(click.style("\n🚨 SMURF ALERT DETECTED!", fg="red", bold=True))

    click.echo(f"\n💡 Recommendation: {report.fairness_audit.recommendation}")
    click.echo(f"🔧 Total tokens used: {result.total_tokens}")
    click.echo(f"⚡ Parallel agents: {', '.join(result.parallel_agents)}")


@cli.command()
@click.option("--format", "-f", type=click.Choice(["text", "json"]), default="text")
def report(format: str):
    """Generate a full report for all sample matches."""
    click.echo(click.style("📋 MatchMint Full Report", fg="magenta", bold=True))
    click.echo("=" * 50)

    data = load_sample_data()
    matches = data["matches"]

    results = []
    for m in matches:
        result = asyncio.run(run_pipeline(m["player_a"], m["player_b"], m["winner"]))
        results.append(result)

    if format == "json":
        output = [r.model_dump() for r in results]
        click.echo(json.dumps(output, indent=2))
    else:
        for i, result in enumerate(results):
            r = result.match_report
            click.echo(f"\n--- Match {i+1} ---")
            click.echo(f"  {r.player_a.username} vs {r.player_b.username}")
            click.echo(f"  Fairness: {r.fairness_audit.fairness_score:.2f} | ELO Gap: {r.fairness_audit.elo_gap}")
            click.echo(f"  Smurf: {'⚠️ YES' if r.fairness_audit.smurf_alert else '✅ No'}")
            click.echo(f"  Tokens: {result.total_tokens}")

    click.echo(f"\n✅ Analyzed {len(results)} matches")


@cli.command()
def demo():
    """Run a quick demo with sample data."""
    click.echo(click.style("🎮 MatchMint Demo", fg="magenta", bold=True))
    click.echo("=" * 50)
    click.echo("\n🔄 Running 5-agent pipeline...")
    click.echo("   1. Player Profiler (deterministic)")
    click.echo("   2. ELO Calculator (mimo-v2.5) ⚡ parallel")
    click.echo("   3. Reward Tuner (mimo-v2.5) ⚡ parallel")
    click.echo("   4. Fairness Auditor (mimo-v2.5pro)")
    click.echo("   5. Match Reporter (mimo-v2.5)")

    # Normal match
    click.echo(click.style("\n\n--- Scenario 1: Fair Match ---", fg="cyan"))
    result = asyncio.run(run_pipeline("player_001", "player_002", "player_001"))
    r = result.match_report
    click.echo(f"  {r.player_a.username} vs {r.player_b.username}")
    click.echo(f"  Fairness: {r.fairness_audit.fairness_score:.2f}")
    click.echo(f"  Result: {r.summary}")

    # Smurf match
    click.echo(click.style("\n--- Scenario 2: Smurf Detection ---", fg="yellow"))
    result2 = asyncio.run(run_pipeline("player_005", "player_006", "player_006"))
    r2 = result2.match_report
    click.echo(f"  {r2.player_a.username} vs {r2.player_b.username}")
    click.echo(f"  Fairness: {r2.fairness_audit.fairness_score:.2f}")
    click.echo(click.style(f"  🚨 Smurf Alert: {r2.fairness_audit.smurf_alert}", fg="red"))
    click.echo(f"  Result: {r2.summary}")

    click.echo(click.style("\n\n✅ Demo complete! Total pipeline tokens: "
                           f"{result.total_tokens + result2.total_tokens}", fg="green"))


if __name__ == "__main__":
    cli()
