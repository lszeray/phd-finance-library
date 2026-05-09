"""Optimal distinctiveness measures."""
# References:
#   - zhao2017optimal : optimal distinctiveness theoretical anchor
#   - hoberg2016text : text-based product-market distance (operationalization)


def distinctiveness_from_distance(distance_matrix, axis: str = "row"):
    """Mean pairwise distance from a firm to its peers in product space.

    Operationalization [@zhao2017optimal §_]; distance built from text similarity
    [@hoberg2016text §_].
    """
    raise NotImplementedError("Promoted in a later replication.")
