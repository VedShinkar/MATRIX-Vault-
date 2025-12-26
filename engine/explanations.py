"""
This file contains conceptual explanations for each level of the Vault.
These explanations are shown when a student makes a mistake or during reflection.
They are written to reinforce understanding, not just correctness.
"""

# =========================
# LEVEL 1 — RANK OF MATRIX
# =========================

def level1_rank_explanation():
    return (
        "The rank of a matrix represents the number of linearly independent rows or columns.\n\n"
        "To find the rank, we use row operations to reduce the matrix into echelon or "
        "reduced row echelon form (RREF).\n\n"
        "Row operations do NOT change linear independence. They only simplify the matrix.\n\n"
        "Common mistake:\n"
        "• Counting rows instead of independent rows\n"
        "• Forgetting that a row of all zeros does not contribute to rank\n\n"
        "Key idea:\n"
        "Rank measures structural strength, not size."
    )


# =========================
# LEVEL 2 — EIGENVALUES
# =========================

def level2_eigen_explanation():
    return (
        "Eigenvalues describe how a matrix transforms space.\n\n"
        "An eigenvector is a direction that does not change direction after transformation.\n"
        "The eigenvalue tells us how much that direction is stretched or compressed.\n\n"
        "To find eigenvalues, we solve the characteristic equation:\n"
        "det(A − λI) = 0\n\n"
        "Common mistake:\n"
        "• Forgetting to subtract λI from A\n"
        "• Treating eigenvalues like ordinary solutions\n\n"
        "Key idea:\n"
        "Eigenvalues reveal invariant directions hidden inside transformations."
    )


# =========================
# LEVEL 3 — TAYLOR / MACLAURIN
# =========================

def level3_taylor_explanation():
    return (
        "Taylor and Maclaurin series approximate functions using derivatives.\n\n"
        "A function can be rebuilt locally around a point using:\n"
        "• Function value\n"
        "• First derivative\n"
        "• Higher derivatives\n\n"
        "Maclaurin series is a Taylor series expanded about x = 0.\n\n"
        "Adding more terms improves accuracy, but never gives a perfect reconstruction.\n\n"
        "Common mistake:\n"
        "• Assuming approximation is exact\n"
        "• Ignoring higher-order error terms\n\n"
        "Key idea:\n"
        "Local behavior determines global approximation."
    )


# =========================
# LEVEL 4 — DERIVATIVES
# =========================

def level4_derivative_explanation():
    return (
        "Derivatives describe how quantities change.\n\n"
        "• First derivative → rate of change (velocity)\n"
        "• Second derivative → change of rate (acceleration)\n\n"
        "Higher derivatives reveal deeper layers of system behavior.\n\n"
        "In motion-based systems, understanding only position is not enough.\n"
        "We must understand how position itself changes over time.\n\n"
        "Common mistake:\n"
        "• Treating derivatives as algebraic symbols instead of physical meaning\n\n"
        "Key idea:\n"
        "Motion is revealed layer by layer through differentiation."
    )


# =========================
# LEVEL 5 — LEIBNIZ RULE
# =========================

def level5_leibniz_explanation():
    return (
        "Leibniz Rule is used when both the integrand AND the limits depend on a variable.\n\n"
        "Total change comes from:\n"
        "• Change inside the integral\n"
        "• Change of the upper limit\n"
        "• Change of the lower limit\n\n"
        "Ignoring any of these gives an incomplete result.\n\n"
        "Mathematically:\n"
        "d/dx ∫ₐ(x)ᵇ(x) f(x,t) dt = ∫ₐᵇ ∂f/∂x dt + f(x,b)b' − f(x,a)a'\n\n"
        "Common mistake:\n"
        "• Differentiating only the integral\n"
        "• Forgetting moving boundaries\n\n"
        "Key idea:\n"
        "When boundaries move, change must be shared."
    )


# =========================
# LEVEL 6 — PARTIAL FRACTIONS
# =========================

def level6_partial_fraction_explanation():
    return (
        "Partial fractions simplify complex rational expressions.\n\n"
        "A complicated denominator can hide simpler components.\n"
        "By decomposing it, integration and analysis become manageable.\n\n"
        "This method is essential before applying techniques like Laplace transforms.\n\n"
        "Common mistake:\n"
        "• Incorrect factorization of the denominator\n"
        "• Missing constants during decomposition\n\n"
        "Key idea:\n"
        "Complex systems are controlled by separating them into simpler parts."
    )


# =========================
# LEVEL 7 — EXACT DIFFERENTIAL EQUATIONS
# =========================

def level7_exact_equation_explanation():
    return (
        "An exact differential equation represents a conserved system.\n\n"
        "If M(x,y)dx + N(x,y)dy = 0 is exact, then:\n"
        "∂M/∂y = ∂N/∂x\n\n"
        "This means the final state depends only on the start and end points, not the path.\n\n"
        "Such systems store energy and follow conservation laws.\n\n"
        "Common mistake:\n"
        "• Not checking partial derivatives correctly\n"
        "• Assuming all equations are exact\n\n"
        "Key idea:\n"
        "True balance remembers no path."
    )


# =========================
# GENERIC FALLBACK
# =========================

def generic_explanation():
    return (
        "Re-examine the underlying concept and method.\n"
        "Understanding the idea is more important than the final answer."
    )
