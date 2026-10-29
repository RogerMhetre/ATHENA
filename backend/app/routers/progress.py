from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import UserProgress, User
from app.dependencies import get_current_user

router = APIRouter(prefix="/progress", tags=["Player Progress"])


@router.get("")
def get_progress(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    progress = db.query(UserProgress).filter(
        UserProgress.user_id == current_user.id
    ).first()

    if not progress:
        progress = UserProgress(
            user_id=current_user.id,
            level=1,
            xp=0,
            progress=0
        )

        db.add(progress)
        db.commit()
        db.refresh(progress)

    return {
        "level": progress.level,
        "xp": progress.xp,
        "progress": progress.progress,
        "current_scene": progress.current_scene
    }


@router.post("/xp")
def add_xp(
    amount: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    progress = db.query(UserProgress).filter(
        UserProgress.user_id == current_user.id
    ).first()

    if not progress:
        progress = UserProgress(
            user_id=current_user.id,
            level=1,
            xp=0,
            progress=0
        )
        db.add(progress)

    progress.xp += amount

    while progress.xp >= 100:
        progress.xp -= 100
        progress.level += 1

    db.commit()
    db.refresh(progress)

    return {
        "message": "XP updated",
        "level": progress.level,
        "xp": progress.xp,
        "progress": progress.progress
    }

@router.post("/scene")
def save_scene(
    scene_name: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    progress = db.query(UserProgress).filter(
        UserProgress.user_id == current_user.id
    ).first()

    if not progress:
        progress = UserProgress(
            user_id=current_user.id,
            level=1,
            xp=0,
            progress=0,
            current_scene=scene_name
        )
        db.add(progress)
    else:
        progress.current_scene = scene_name

    db.commit()
    db.refresh(progress)

    return {
        "message": "Scene saved",
        "current_scene": progress.current_scene
    }