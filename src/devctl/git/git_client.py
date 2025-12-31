from git import Repo, exc
from pathlib import Path
from typing import List, Dict, Any
from collections import Counter

class GitIntelligence:
    def __init__(self, project_path: Path):
        self.project_path = project_path
        try:
            self.repo = Repo(project_path, search_parent_directories=True)
        except exc.InvalidGitRepositoryError:
            self.repo = None

    def is_repo(self) -> bool:
        return self.repo is not None

    def get_summary(self) -> Dict[str, Any]:
        if not self.repo:
            return {"error": "Not a git repository"}
        
        commits = list(self.repo.iter_commits(max_count=100))
        hotspots = self._get_hotspots(commits)
        
        return {
            "branch": self.repo.active_branch.name,
            "commit_count_sampled": len(commits),
            "latest_commit": str(commits[0].hexsha)[:8] if commits else None,
            "hotspots": hotspots,
            "authors": len(set(c.author.email for c in commits))
        }

    def _get_hotspots(self, commits: List[Any], limit: int = 5) -> List[Dict[str, Any]]:
        """
        Identify files with high churn (frequent changes).
        """
        file_changes = Counter()
        for commit in commits:
            for file in commit.stats.files:
                file_changes[file] += 1
        
        return [{"file": f, "changes": c} for f, c in file_changes.most_common(limit)]

    def detect_risks(self) -> List[str]:
        """
        Detect potential risks like large files or uncommitted changes.
        """
        risks = []
        if self.repo and self.repo.is_dirty():
            risks.append("Uncommitted changes detected")
        
        # Check for large files in untracked
        for file in self.repo.untracked_files:
            file_path = self.project_path / file
            if file_path.exists() and file_path.stat().st_size > 10 * 1024 * 1024: # 10MB
                risks.append(f"Large untracked file detected: {file}")
                
        return risks

    def generate_commit_message(self) -> str:
        """
        Generate a commit message based on staged changes.
        """
        if not self.repo: return "Initial commit"
        
        diff = self.repo.git.diff("--cached", "--name-status")
        if not diff:
            return "chore: no changes staged"
            
        changes = diff.split('\n')
        modified = [c.split('\t')[1] for c in changes if c.startswith('M')]
        added = [c.split('\t')[1] for c in changes if c.startswith('A')]
        deleted = [c.split('\t')[1] for c in changes if c.startswith('D')]
        
        if added:
            return f"feat: add {', '.join(added[:3])}"
        if modified:
            return f"fix: update {', '.join(modified[:3])}"
        if deleted:
            return f"refactor: remove {', '.join(deleted[:3])}"
            
        return "chore: update project"

    def list_stale_branches(self) -> List[str]:
        """
        List branches that haven't been touched in 30 days.
        """
        # This is a bit complex for a local-first tool without remote access sometimes,
        # but we can check local commit dates.
        import time
        stale = []
        now = time.time()
        for branch in self.repo.branches:
            if now - branch.commit.committed_date > 30 * 24 * 3600:
                stale.append(branch.name)
        return stale
