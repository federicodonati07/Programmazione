from NaryTree import NaryTree

unbalanced_tree = NaryTree(1, [
    NaryTree(2, [
        NaryTree(5, [
            NaryTree(10, [
                NaryTree(15, [
                    NaryTree(20),
                    NaryTree(21)
                ]),
                NaryTree(16)
            ]),
            NaryTree(11)
        ]),
        NaryTree(6)
    ]),
    NaryTree(3, [
        NaryTree(7),
        NaryTree(8, [
            NaryTree(12, [
                NaryTree(17),
                NaryTree(18, [
                    NaryTree(22, [
                        NaryTree(25),
                        NaryTree(26)
                    ])
                ])
            ])
        ])
    ]),
    NaryTree(4, [
        NaryTree(9, [
            NaryTree(13),
            NaryTree(14, [
                NaryTree(19)
            ])
        ])
    ]),
    NaryTree(23)
])