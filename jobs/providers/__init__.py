"""Job-source providers: Serper (LinkedIn + ATS discovery) and public ATS JSON APIs.

Every provider returns records in the one shape defined by `base.normalized_job`, so the rest
of the pipeline (match / telegram / run) never branches on where a job came from.
"""
