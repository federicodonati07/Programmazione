from NaryTree import NaryTree

balanced_tree = NaryTree(1, [
    NaryTree(2, [
        NaryTree(5, [
            NaryTree(14),
            NaryTree(15),
            NaryTree(16)
        ]),
        NaryTree(6, [
            NaryTree(17),
            NaryTree(18),
            NaryTree(19)
        ]),
        NaryTree(7, [
            NaryTree(20),
            NaryTree(21),
            NaryTree(22)
        ])
    ]),
    NaryTree(3, [
        NaryTree(8, [
            NaryTree(23),
            NaryTree(24),
            NaryTree(25)
        ]),
        NaryTree(9, [
            NaryTree(26),
            NaryTree(27),
            NaryTree(28)
        ]),
        NaryTree(10, [
            NaryTree(29),
            NaryTree(30),
            NaryTree(31)
        ])
    ]),
    NaryTree(4, [
        NaryTree(11, [
            NaryTree(32),
            NaryTree(33),
            NaryTree(34)
        ]),
        NaryTree(12, [
            NaryTree(35),
            NaryTree(36),
            NaryTree(37)
        ]),
        NaryTree(13, [
            NaryTree(38),
            NaryTree(39),
            NaryTree(40)
        ])
    ])
])