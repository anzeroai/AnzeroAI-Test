from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db

from app.services.security_evidence_service import (

    get_all_evidence,

    get_evidence_by_id,

    delete_evidence

)

router = APIRouter()


@router.get("")
def list_evidence(

    db: Session = Depends(get_db)

):

    evidence = get_all_evidence(db)

    return {

        "count": len(evidence),

        "security_evidence": evidence

    }


@router.get("/{evidence_id}")
def get_evidence(

    evidence_id: int,

    db: Session = Depends(get_db)

):

    evidence = get_evidence_by_id(

        db,

        evidence_id

    )

    if evidence is None:

        raise HTTPException(

            status_code=404,

            detail="Evidence not found."

        )

    return evidence


@router.delete("/{evidence_id}")
def remove_evidence(

    evidence_id: int,

    db: Session = Depends(get_db)

):

    evidence = delete_evidence(

        db,

        evidence_id

    )

    if evidence is None:

        raise HTTPException(

            status_code=404,

            detail="Evidence not found."

        )

    return {

        "message": "Evidence deleted."

    }